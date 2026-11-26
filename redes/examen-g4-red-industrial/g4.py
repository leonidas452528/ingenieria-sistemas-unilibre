#!/usr/bin/env python3
"""Examen G4 red industrial e IoT — plan VLSM, configs IOS, consola y despliegue.

  python3 g4.py plan                 # genera configs/*.txt y VLSM_G4.xlsx
  python3 g4.py boot [/dev/ttyUSB0]  # 1) por consola: IP de gestión + telnet en cada equipo
  python3 g4.py push                 # 2) por red (telnet): config completa + write + evidencias

Solo librería estándar (pyserial/netmiko no se pueden instalar en esta red).
"""
import ipaddress, json, math, os, re, select, shutil, socket, sys, termios, time, tty

BLOCK = ipaddress.ip_network("172.16.0.0/21")
USER = PWD = "cisco"
TRUNK_IF, TRANSIT_IF = "GigabitEthernet0/0", "GigabitEthernet0/1"   # por defecto; 'boot' detecta las reales
IFACES_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "interfaces.json")
try:   # interfaces detectadas por consola en cada router (2811 = FastEthernet, 2821/2851/2900 = Gigabit)
    IFACES = json.load(open(IFACES_FILE))
except (OSError, ValueError):
    IFACES = {}
if "Router0" in IFACES:
    TRUNK_IF, TRANSIT_IF = IFACES["Router0"]


def short(ifname):
    return ifname.replace("GigabitEthernet", "Gi").replace("FastEthernet", "Fa")


TRUNK_S, TRANSIT_S = short(TRUNK_IF), short(TRANSIT_IF)
MODEL = "2811" if TRUNK_IF.startswith("Fast") else "2900"


def router_ifs(i):
    """(interfaz trunk 0/0, interfaz tránsito 0/1) de Router i."""
    return tuple(IFACES.get(f"Router{i}", (TRUNK_IF, TRANSIT_IF)))
VLAN_R5 = 300                     # VLAN interna del switch para el "central" (sin usuarios)
# red, hosts mínimos, vlan, router (según la imagen del examen)
NETS = [("R1", 50, 310, 0), ("R2", 400, 320, 0), ("R3", 120, 330, 1), ("R4", 35, 340, 1),
        ("R6", 65, 350, 2), ("R7", 180, 360, 2), ("R8", 90, 370, 3), ("R9", 28, 380, 3),
        ("R5", 4, None, None)]
# 3 switches físicos para los 5 del enunciado:
#   SW-G4 (3560)          = switch Central (Cluster1, tránsito R5) · puertos sin prefijo (Fa0/x)
#   SW0-1 (2960-S 48 p.)  = Switch0 (Gi1/0/1-24) + Switch1 (Gi1/0/25-48) · "SW0-1 Gi1/0/x"
#   SW2-3 (2960 24TT)     = Switch2 (Fa0/1-12) + Switch3 (Fa0/13-24) · "SW2-3 Fa0/x"
# Cada switch de acceso solo se conecta a su router (como en el enunciado).
ACC = [  # hostname, red de gestión, {vlan: puertos access}, {router: puerto trunk}, prefijo corto, prefijo IOS,
         # rangos que se dejan de fábrica (sin el trunk por donde llega la gestión)
    ("SW0-1", "R4", {310: [1, 2, 3, 4], 320: [5, 6, 7, 8], 330: [25, 26, 27, 28], 340: [29, 30, 31, 32]},
     {0: 24, 1: 48}, "Gi1/0/", "GigabitEthernet1/0/", ["GigabitEthernet1/0/1 - 47"]),
    ("SW2-3", "R9", {350: [1, 2, 3, 4], 360: [5, 6, 7, 8], 370: [13, 14, 15, 16], 380: [17, 18, 19, 20]},
     {2: 12, 3: 24}, "Fa0/", "FastEthernet0/", ["FastEthernet0/1 - 23", "GigabitEthernet0/1 - 2"]),
]
PORTS = {  # puerto: (switch del enunciado, uso, vlan | lista de vlans si trunk)
    "Fa0/20": ("Central", "LAPTOP gestion", [VLAN_R5]),
    **{f"Fa0/{21 + i}": ("Central", f"TRANSITO Router{i} {TRANSIT_S}", VLAN_R5) for i in range(4)},
    "SW0-1 Gi1/0/24": ("Switch0", "TRUNK Router0", [310, 320]),
    "SW0-1 Gi1/0/1": ("Switch0", "SRV-HTTP", 310), "SW0-1 Gi1/0/2": ("Switch0", "PC-R1", 310),
    "SW0-1 Gi1/0/5": ("Switch0", "PC-R2", 320),
    "SW0-1 Gi1/0/48": ("Switch1", "TRUNK Router1", [330, 340]),
    "SW0-1 Gi1/0/25": ("Switch1", "PC-R3", 330), "SW0-1 Gi1/0/29": ("Switch1", "PC-R4", 340),
    "SW2-3 Fa0/12": ("Switch2", "TRUNK Router2", [350, 360]),
    "SW2-3 Fa0/1": ("Switch2", "SRV-DNS", 350), "SW2-3 Fa0/2": ("Switch2", "PC-R6", 350),
    "SW2-3 Fa0/5": ("Switch2", "PC-R7", 360),
    "SW2-3 Fa0/24": ("Switch3", "TRUNK Router3", [370, 380]),
    "SW2-3 Fa0/13": ("Switch3", "PC-R8", 370), "SW2-3 Fa0/17": ("Switch3", "PC-R9", 380),
}


def phys(port):
    """('SW0-1', 'Gi1/0/48') para 'SW0-1 Gi1/0/48'; ('SW-G4', 'Fa0/21') para 'Fa0/21'."""
    return tuple(port.split(" ", 1)) if " " in port else ("SW-G4", port)


def vlsm():
    out, cur = [], int(BLOCK.network_address)
    for name, hosts, vlan, rt in sorted(NETS, key=lambda n: -n[1]):
        bits = math.ceil(math.log2(hosts + 2))
        net = ipaddress.ip_network(f"{ipaddress.ip_address(cur)}/{32 - bits}")
        out.append(dict(name=name, hosts=hosts, vlan=vlan, rt=rt, bits=bits, net=net, hl=list(net.hosts())))
        cur += 2 ** bits
    return out


PLAN = vlsm()
NET = {p["name"]: p for p in PLAN}
R5 = NET["R5"]["hl"]                       # .33-.36 routers, .37 switch, .38 laptop
RT_IP = R5[:4]
SW_IP, LAPTOP_IP = R5[4], R5[5]
HTTP_IP, DNS_IP = NET["R1"]["hl"][1], NET["R6"]["hl"][1]   # [0] es el gateway


def base(host):
    return [f"hostname {host}", "no ip domain-lookup", f"enable secret {PWD}",
            f"username {USER} privilege 15 secret {PWD}",
            "line con 0", " logging synchronous", " exec-timeout 0 0",
            "line vty 0 4", " login local", " transport input telnet", " exec-timeout 30 0", "exit"]


def rt_boot(i):
    m = NET["R5"]["net"].netmask
    return base(f"Router{i}") + [f"interface {router_ifs(i)[1]}", f" description TRANSITO R5 (Cluster1)",
                                 f" ip address {RT_IP[i]} {m}", " no shutdown", "exit"]


def rt_full(i):
    trunk = router_ifs(i)[0]
    c = rt_boot(i) + [f"interface {trunk}", " description TRUNK 802.1Q a Switch%d" % i, " no shutdown", "exit"]
    for p in PLAN:
        if p["rt"] == i:
            c += [f"interface {trunk}.{p['vlan']}", f" description {p['name']} VLAN {p['vlan']}",
                  f" encapsulation dot1Q {p['vlan']}", f" ip address {p['hl'][0]} {p['net'].netmask}", "exit"]
    for p in PLAN:
        if p["rt"] not in (i, None):
            c.append(f"ip route {p['net'].network_address} {p['net'].netmask} {RT_IP[p['rt']]}")
    return c


def access(port, vlan, desc):
    return [f"interface {port}", f" description {desc}", " switchport mode access",
            f" switchport access vlan {vlan}", " spanning-tree portfast", " no shutdown", "exit"]


def port_cfg(port, vs, use, v):
    if not isinstance(v, list):
        return access(port, v, f"[{vs}] {use}")
    return [f"interface {port}", f" description [{vs}] {use}", " switchport trunk encapsulation dot1q",
            " switchport mode trunk", " switchport trunk allowed vlan " + ",".join(map(str, v)),
            " switchport nonegotiate", " no shutdown", "exit"]


def sw_boot():
    c = base("SW-G4") + [f"vlan {VLAN_R5}", " name TRANSITO_R5", "exit"]
    for port, (vs, use, v) in PORTS.items():
        if vs == "Central" and " " not in port:
            c += port_cfg(port, vs, use, v)
    return c + ["interface Vlan%d" % VLAN_R5, " description Gestion (sin gateways de usuario)",
                f" ip address {SW_IP} {NET['R5']['net'].netmask}", " no shutdown", "exit", "no ip routing",
                f"ip default-gateway {RT_IP[0]}"]   # gestión del switch alcanzable desde cualquier VLAN


def sw_full():
    c = sw_boot()
    gone = [n[2] for n in NETS if n[2]]
    c += ["default interface range FastEthernet0/1 - 19", "no vlan " + ",".join(map(str, gone))]   # el central no lleva VLAN de usuario
    for port, (vs, use, v) in PORTS.items():
        if vs != "Central" and " " not in port:
            c += port_cfg(port, vs, use, v)
    return c


# Modificación del docente (30/10, guardada en SW0-1): una SVI por VLAN. Puso Vlan310 = 172.16.4.130 (la IP del
# servidor HTTP); se resolvió moviendo esa SVI a 172.16.4.189. La gestión de SW0-1 quedó en Vlan340 = 172.16.4.194.
SVI_DOCENTE = {"SW0-1": {310: "172.16.4.189", 320: "172.16.0.3", 330: "172.16.3.2", 340: "172.16.4.194"}}


def acc_ip(k):
    red = NET[ACC[k][1]]
    ip = SVI_DOCENTE.get(ACC[k][0], {}).get(red["vlan"])
    return (ipaddress.ip_address(ip) if ip else red["hl"][-2]), red["net"].netmask, red["hl"][0], red["vlan"]


def acc_ports(k):
    """{puerto corto (Gi1/0/x o Fa0/x): vlan} de los bloques access del switch k."""
    return {f"{ACC[k][4]}{n}": v for v, ports in ACC[k][2].items() for n in ports}


def acc_full(k):
    name, _, blocks, trunks, short, ios, resets = ACC[k]
    ip, mask, gw, mvlan = acc_ip(k)
    mine = sorted(blocks)
    others = [n[2] for n in NETS if n[2] and n[2] not in mine]
    c = base(name) + ["no vlan " + ",".join(map(str, others))] + [f"default interface range {r}" for r in resets]
    for p in PLAN:
        if p["vlan"] in mine:
            c += [f"vlan {p['vlan']}", f" name {p['name']}", "exit"]
    labels = {phys(q)[1]: use for q, (vs, use, v) in PORTS.items() if phys(q)[0] == name}
    for port, v in acc_ports(k).items():
        c += access(port.replace(short, ios), v, labels.get(port, f"PC VLAN {v}"))
    for r, n in trunks.items():
        vl = [p["vlan"] for p in PLAN if p["rt"] == r]
        c += [f"interface {ios}{n}", f" description TRUNK Router{r} {TRUNK_S}", " switchport mode trunk",
              " switchport trunk allowed vlan " + ",".join(map(str, sorted(vl))), " switchport nonegotiate",
              " no shutdown", "exit"]
    c += [f"interface Vlan{mvlan}", " description Gestion (no es gateway de usuarios)", f" ip address {ip} {mask}",
          " no shutdown", "exit"]
    for v, a in SVI_DOCENTE.get(name, {}).items():
        if v != mvlan:
            c += [f"interface Vlan{v}", " description SVI agregada por el docente (no es gateway)",
                  f" ip address {a} {NET[next(p['name'] for p in PLAN if p['vlan'] == v)]['net'].netmask}",
                  " no shutdown", "exit"]
    c += ["interface Vlan1", " no ip address", " shutdown", "exit", f"ip default-gateway {gw}"]
    return c


DEVICES = [("SW-G4", SW_IP, sw_boot, sw_full)] + \
          [(f"Router{i}", RT_IP[i], (lambda i=i: rt_boot(i)), (lambda i=i: rt_full(i))) for i in range(4)] + \
          [(ACC[k][0], acc_ip(k)[0], (lambda k=k: acc_full(k)), (lambda k=k: acc_full(k))) for k in range(2)]
PROMPT = r"[\w.\-]+(\([\w\-/.]+\))?[#>]\s*$"


# ---------- transporte: consola serie o telnet, misma interfaz ----------
class Link:
    def expect(self, pat, t=10):
        buf, end = "", time.time() + t
        while time.time() < end:
            if select.select([self.fd], [], [], 0.3)[0]:
                buf += self.recv().decode(errors="ignore")
                if "--More--" in buf[-40:]:
                    self.send(b" ")
            if re.search(pat, buf):
                break
        return buf

    def cmd(self, line, t=10):
        self.send(line.encode() + b"\r")
        return self.expect(PROMPT, t)

    def configure(self, lines, log=print):
        self.cmd("configure terminal")
        for line in lines:
            out = self.cmd(line)
            err = [l for l in out.splitlines() if l.lstrip().startswith("% ")]
            if err:   # IOS marca errores con "% Invalid", "% Incomplete"...
                log(f"   !! {line.strip()} -> {err[0].strip()}")
        self.cmd("end")
        self.cmd("write memory", 30)


class Serial(Link):
    def __init__(self, dev, baud=9600):
        self.fd = os.open(dev, os.O_RDWR | os.O_NOCTTY)
        tty.setraw(self.fd)
        a = termios.tcgetattr(self.fd)
        a[2] |= termios.CLOCAL | termios.CREAD
        a[4] = a[5] = getattr(termios, f"B{baud}")
        termios.tcsetattr(self.fd, termios.TCSANOW, a)

    def send(self, b):
        os.write(self.fd, b)
        time.sleep(0.05)   # ponytail: ritmo fijo para 9600 baudios; subir si la consola pierde caracteres

    def recv(self):
        return os.read(self.fd, 4096)

    def wake(self):
        """Lleva el equipo a modo privilegiado (#) desde cualquier estado tras el arranque."""
        for _ in range(15):
            out = self.cmd("", 3)
            if "yes/no" in out:
                self.cmd("no", 15)
            elif re.search(r">\s*$", out):
                self.cmd("enable")
            elif re.search(r"#\s*$", out) and "(config" not in out:
                self.cmd("terminal length 0")
                return True
            elif "(config" in out:
                self.cmd("end")
        return False


class Telnet(Link):
    def __init__(self, host):
        self.s = socket.create_connection((str(host), 23), timeout=8)
        self.fd = self.s.fileno()

    def send(self, b):
        self.s.sendall(b)

    def recv(self):
        data, out, i = self.s.recv(4096), bytearray(), 0
        while i < len(data):   # rechazar toda opción telnet (IAC DO/WILL x -> WONT/DONT x)
            if data[i] == 255 and i + 2 < len(data) and data[i + 1] in (251, 252, 253, 254):
                self.s.sendall(bytes([255, 252 if data[i + 1] == 253 else 254, data[i + 2]]))
                i += 3
            elif data[i] == 255:
                i += 2
            else:
                out.append(data[i]); i += 1
        return bytes(out)

    def login(self):
        self.expect("sername:")
        self.send(USER.encode() + b"\r")
        self.expect("assword:")
        self.send(PWD.encode() + b"\r")
        if not re.search(r"#\s*$", self.expect(PROMPT)):
            raise SystemExit("login falló (¿boot hecho? ¿credenciales?)")
        self.cmd("terminal length 0")


# ---------- comandos ----------
def plan():
    os.makedirs("configs", exist_ok=True)
    for name, ip, boot, full in DEVICES:
        with open(f"configs/{name}.txt", "w") as f:
            f.write(f"! {name} — gestión {ip}\n! ===== 1) BOOT por consola =====\n" + "\n".join(boot())
                    + "\n! ===== 2) COMPLETA (incluye el boot) =====\n" + "\n".join(full()) + "\nend\nwrite memory\n")
    import vlsm_excel, diagrama
    vlsm_excel.build(PLAN, PORTS, "VLSM_G4.xlsx", TRUNK_S,
                     {red: (name, int(acc_ip(k)[0]) - int(NET[red]["net"].network_address))
                      for k, (name, red, *_) in enumerate(ACC)})
    diagrama.build(PLAN, PORTS, RT_IP, SW_IP, LAPTOP_IP, HTTP_IP, DNS_IP, TRUNK_IF, TRANSIT_IF, "diagrama_logico.svg", MODEL)
    print("configs/, VLSM_G4.xlsx y diagrama_logico.svg generados")
    for p in PLAN:
        print(f"{p['name']:3} vlan {p['vlan'] or '-':>4}  {str(p['net']):18} gw {p['hl'][0]}")
    print(f"HTTP {HTTP_IP}  DNS {DNS_IP}  switch {SW_IP}  laptop {LAPTOP_IP}/29 en Fa0/20")


def detect_ifs(link, name):
    """Lee las dos primeras interfaces Ethernet del router y las guarda en interfaces.json."""
    out = link.cmd("show ip interface brief", 15)
    found = re.findall(r"^((?:Fast|Gigabit)Ethernet0/[01])\s", out, re.M)
    if len(found) < 2:
        print(f"   !! no detecté las interfaces de {name}; uso {router_ifs(int(name[-1]))}")
        return
    IFACES[name] = found[:2]
    with open(IFACES_FILE, "w") as f:
        json.dump(IFACES, f, indent=1)
    print(f"   interfaces de {name}: trunk {found[0]}, tránsito {found[1]}")


def boot(dev="/dev/ttyUSB0"):
    """Única pasada por consola: deja cada equipo con su configuración COMPLETA y guardada."""
    print("Orden: primero el switch (lleva la VLAN de tránsito), luego los routers.\n"
          "Si un equipo trae config vieja: 'write erase' + 'reload' (y en el switch 'delete flash:vlan.dat').")
    for name, ip, _, full in DEVICES:
        if input(f"\n>> Conecta la consola a {name} y pulsa ENTER ('s' = saltar): ").strip().lower() == "s":
            continue
        link = Serial(dev)
        if not link.wake():
            print(f"   no obtuve prompt '#' en {name}; ¿password de enable puesto? hazlo a mano con minicom")
            continue
        if name.startswith("Router"):
            detect_ifs(link, name)
        link.configure(full(), log=lambda m: print(m, flush=True))
        os.close(link.fd)
        print(f"   {name} configurado y guardado · telnet {ip} (cisco/cisco)")
    print("\nAhora: cable de red de la laptop a Fa0/20, 'sudo python3 g4.py hosts up' y luego 'python3 g4.py push'\n"
          "(push verifica por telnet y guarda evidencias). Después: 'python3 g4.py plan && python3 informe.py'.")


VERIFY_SW = ["show vlan brief", "show interfaces trunk", "show interfaces status", "show running-config"]
VERIFY_RT = ["show ip interface brief", "show ip route", "show running-config"]


def push(only=None):
    os.makedirs("evidencias", exist_ok=True)
    for name, ip, _, full in DEVICES:
        if only and name not in only:
            continue
        print(f"== {name} ({ip})")
        t = Telnet(ip)
        t.login()
        t.configure(full())
        cmds = VERIFY_SW if name.startswith("SW") else VERIFY_RT + [
            f"ping {p['hl'][0]} repeat 3" for p in PLAN if p["rt"] not in (None, int(name[-1]))]
        with open(f"evidencias/{name}.txt", "w") as f:
            for c in cmds:
                f.write(t.cmd(c, 40))
        t.s.close()
        print(f"   ok, evidencias/{name}.txt")


def virtual_hosts():
    """(netns, vlan, ip/prefijo, gateway): un PC por VLAN + servidores HTTP y DNS."""
    h = [(p["name"].lower(), p["vlan"], f"{p['hl'][-1]}/{p['net'].prefixlen}", p["hl"][0]) for p in PLAN if p["vlan"]]
    h += [("http", 310, f"{HTTP_IP}/{NET['R1']['net'].prefixlen}", NET["R1"]["hl"][0]),
          ("dns", 350, f"{DNS_IP}/{NET['R6']['net'].prefixlen}", NET["R6"]["hl"][0])]
    return [x for x in h if x[1] in PORTS["Fa0/20"][2]]   # solo VLAN que llegan por el trunk de la laptop


def pc_table():
    """PC físico que se mueve de puerto: una fila por red (IP = red + 10, distinta de los hosts virtuales)."""
    rows = []
    for p in PLAN:
        if p["vlan"]:
            port = next(q for q, v in PORTS.items() if v[1] == f"PC-{p['name']}")
            rows.append(dict(ns=p["name"].lower(), host=f"PC-{p['name']}", vlan=p["vlan"], port=port,
                             ip=p["hl"][9], net=p["net"], gw=p["hl"][0]))
    for ns, red, ip, label in (("http", "R1", HTTP_IP, "SRV-HTTP"), ("dns", "R6", DNS_IP, "SRV-DNS")):
        port = next(q for q, v in PORTS.items() if v[1] == label)
        rows.append(dict(ns=ns, host=label, vlan=NET[red]["vlan"], port=port, ip=ip, net=NET[red]["net"],
                         gw=NET[red]["hl"][0]))
    return sorted(rows, key=lambda r: (r["vlan"], r["ns"]))


def sh(c, ok_fail=False):   # sin shell: cada comando es una lista de argumentos
    import subprocess
    r = subprocess.run(c.split(), capture_output=True, text=True)
    if r.returncode and not ok_fail:
        raise SystemExit(f"falló: {c}\n{r.stderr}")
    return r.stdout


def check_nic(nic):
    if not re.fullmatch(r"[\w.-]{1,11}", nic):   # corre como root: solo nombres de interfaz válidos
        raise SystemExit(f"NIC inválida: {nic!r}")


def mkhost(ns, parent, ip, gw):
    """Host en un network namespace, con su propia MAC (macvlan) sobre 'parent'."""
    os.makedirs(f"/etc/netns/{ns}", exist_ok=True)
    with open(f"/etc/netns/{ns}/resolv.conf", "w") as f:
        f.write(f"nameserver {DNS_IP}\nsearch industria.local\n")
    # Ubuntu manda los .local a mDNS y el resto a systemd-resolved del host: forzar el DNS del examen
    with open(f"/etc/netns/{ns}/nsswitch.conf", "w") as f:
        f.write("passwd: files\ngroup: files\nhosts: files dns\n")
    sh(f"ip netns add {ns}")
    sh(f"ip link add link {parent} name h-{ns} type macvlan mode bridge")
    sh(f"ip link set h-{ns} netns {ns}")
    x = f"ip netns exec {ns}"
    for c in ("ip link set lo up", f"ip link set h-{ns} up", f"ip addr add {ip} dev h-{ns}",
              f"ip route add default via {gw}"):
        sh(f"{x} {c}")


def rmhost(ns):
    for pid in sh(f"ip netns pids {ns}", True).split():
        os.kill(int(pid), 15)
    sh(f"ip netns del {ns}", True)
    shutil.rmtree(f"/etc/netns/{ns}", ignore_errors=True)


def server(kind, ns):
    import subprocess
    if kind == "http":
        web = os.path.abspath("web")
        os.makedirs(web, exist_ok=True)
        with open(f"{web}/index.html", "w") as f:
            f.write("<h1>Grupo G4 · Red industrial e IoT</h1><p>Servidor HTTP en R1 Supervisión, VLAN 310, "
                    f"{HTTP_IP}. www.industria.local</p>")
        subprocess.Popen(["ip", "netns", "exec", ns, sys.executable, "-m", "http.server", "80", "--directory", web],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    else:
        sh(f"ip netns exec {ns} dnsmasq --no-resolv --no-hosts -z -i h-{ns} --pid-file=/run/g4-{ns}.pid "
           f"--address=/www.industria.local/{HTTP_IP}")


def hosts(action, nic="enp44s0"):
    """Laptop en el trunk Fa0/20 del central: gestión en VLAN 300 (+ hosts virtuales de las VLAN de usuario que
    lleguen por ese trunk; en el diseño actual el central no lleva ninguna). Requiere sudo."""
    check_nic(nic)
    vlans = sorted({v for _, v, _, _ in virtual_hosts()})
    if action == "down":
        for ns, *_ in virtual_hosts():
            rmhost(ns)
        for v in [VLAN_R5] + vlans:
            sh(f"ip link del {nic}.{v}", True)
        return print("PCs virtuales eliminados")
    sh(f"ip link set {nic} up")
    for v in [VLAN_R5] + vlans:
        sh(f"ip link add link {nic} name {nic}.{v} type vlan id {v}")
        sh(f"ip link set {nic}.{v} up")
    sh(f"ip addr add {LAPTOP_IP}/{NET['R5']['net'].prefixlen} dev {nic}.{VLAN_R5}")
    sh(f"ip route add {BLOCK} via {RT_IP[0]} dev {nic}.{VLAN_R5}")   # gestión de SW0-1/SW2-3 a través de los routers
    for ns, v, ip, gw in virtual_hosts():
        mkhost(ns, f"{nic}.{v}", ip, gw)
        print(f"  {ns:5} VLAN {v}  {ip:20} gw {gw}")
    for kind in ("http", "dns"):
        if any(ns == kind for ns, *_ in virtual_hosts()):
            server(kind, kind)
    print(f"Gestión {LAPTOP_IP} en {nic}.{VLAN_R5} (ruta a {BLOCK} vía {RT_IP[0]}). "
          f"Ya puedes: telnet {RT_IP[0]} · python3 g4.py push")


def pc(name, nic="enp44s0"):
    """Laptop como PC físico en un puerto access: abre una terminal que ES ese PC (hostname, IP, gw, DNS)."""
    import subprocess
    check_nic(nic)
    r = next((r for r in pc_table() if r["ns"] == name.lower()), None)
    if not r:
        raise SystemExit("uso: sudo python3 g4.py pc r1..r9|http|dns")
    rmhost("pc")
    sh(f"ip link set {nic} up")
    mkhost("pc", nic, f"{r['ip']}/{r['net'].prefixlen}", r["gw"])   # sin etiqueta: el puerto access pone la VLAN
    if r["ns"] in ("http", "dns"):
        server(r["ns"], "pc")
    print(f"\n  Cable de la laptop → {' '.join(phys(r['port']))} (VLAN {r['vlan']})\n"
          f"  {r['host']}: {r['ip']} {r['net'].netmask}  gw {r['gw']}  dns {DNS_IP}\n"
          f"  Prueba: ping {r['gw']}  ·  ping <IP de otra red>  ·  nslookup www.industria.local  ·  exit para salir\n")
    try:
        subprocess.run(["ip", "netns", "exec", "pc", "unshare", "--uts", "sh", "-c",
                        f"hostname {r['host']}; exec bash --norc -i"],
                       env={**os.environ, "PS1": f"{r['host']}# "})
    finally:
        rmhost("pc")


def perfiles(action="crear", nic="enp44s0"):
    """Un perfil NetworkManager por fila de pc_table(); luego basta 'nmcli con up PC-R3'. No requiere sudo."""
    import subprocess
    check_nic(nic)
    for r in pc_table():
        subprocess.run(["nmcli", "con", "delete", r["host"]], capture_output=True)
        if action == "borrar":
            continue
        out = subprocess.run(
            ["nmcli", "con", "add", "type", "ethernet", "ifname", nic, "con-name", r["host"],
             "connection.autoconnect", "no", "ipv6.method", "disabled",
             "ipv4.method", "manual", "ipv4.addresses", f"{r['ip']}/{r['net'].prefixlen}",
             "ipv4.dns", str(DNS_IP), "ipv4.dns-search", "~industria.local",   # resolved: .local del examen → DNS
             "ipv4.never-default", "yes", "ipv4.routes", f"{BLOCK} {r['gw']}"],   # el Wi-Fi sigue con internet
            capture_output=True, text=True)
        print(f"  {r['host']:9} {' '.join(phys(r['port'])):15} VLAN {r['vlan']}  {r['ip']}" if out.returncode == 0
              else f"  !! {r['host']}: {out.stderr.strip()}")
    print("Perfiles borrados" if action == "borrar" else
          "Uso: cable al puerto de la tabla → nmcli con up PC-R3   (nmcli con down PC-R3 para soltarlo)")


def tabla():
    print(f"{'Switch y puerto':15} {'VLAN':4}  {'Hostname':9} {'IP':14} {'Máscara':16} {'Gateway':13} DNS")
    for r in pc_table():
        print(f"{' '.join(phys(r['port'])):15} {r['vlan']:<4}  {r['host']:9} {str(r['ip']):14} {str(r['net'].netmask):16} "
              f"{str(r['gw']):13} {DNS_IP}")


def verificar(nic="enp44s0"):
    """Solo lectura: ping a todo + 'show' por telnet en los 7 equipos. Guarda evidencias/verificacion_<hora>.txt."""
    import subprocess
    os.makedirs("evidencias", exist_ok=True)
    path = time.strftime("evidencias/verificacion_%Y%m%d_%H%M%S.txt")
    f = open(path, "w")
    def log(m=""):
        print(m, flush=True)
        f.write(m + "\n")
        f.flush()
    log(f"== Verificación G4 · {time.strftime('%Y-%m-%d %H:%M:%S')}")
    carrier = open(f"/sys/class/net/{nic}/carrier").read().strip() if os.path.exists(f"/sys/class/net/{nic}") else "?"
    log(f"enlace {nic}: {'SÍ' if carrier == '1' else 'NO'}")
    log(subprocess.run(["ip", "-br", "addr"], capture_output=True, text=True).stdout)
    log(subprocess.run(["ip", "route"], capture_output=True, text=True).stdout)
    if not os.path.exists(f"/sys/class/net/{nic}.{VLAN_R5}"):
        log(f"!! falta la gestión: ejecuta antes  sudo python3 g4.py hosts up")
    dests = [(n, ip) for n, ip, *_ in DEVICES] + \
            [(f"GW {p['name']} VLAN {p['vlan']} (Router{p['rt']})", p["hl"][0]) for p in PLAN if p["vlan"]] + \
            [(r["host"], r["ip"]) for r in pc_table()]
    log("== PING desde la laptop (4 paquetes)")
    for n, ip in dests:
        r = subprocess.run(["ping", "-c4", "-W1", "-q", str(ip)], capture_output=True, text=True).stdout
        m = re.search(r"(\d+)% packet loss", r)
        loss = int(m.group(1)) if m else 100
        log(f"  {'OK ' if loss < 100 else 'XX '} {n:32} {str(ip):15} pérdida {loss}%")
    for name, ip, *_ in DEVICES:
        log(f"\n== {name} ({ip}) por telnet")
        try:
            t = Telnet(ip)
            t.login()
        except Exception as e:
            log(f"  !! sin acceso: {e}")
            continue
        cmds = (["show interfaces status", "show interfaces trunk", "show vlan brief"] if name.startswith("SW") else
                ["show ip interface brief", "show ip route"] +
                [f"ping {p['hl'][0]} repeat 2 timeout 1" for p in PLAN if p["vlan"] and p["rt"] != int(name[-1])])
        for c in ["show cdp neighbors"] + cmds:
            log(t.cmd(c, 40).replace("\r", ""))
        t.s.close()
    f.close()
    print(f"\nGuardado en {os.path.abspath(path)}")


def selfcheck():
    nets = [p["net"] for p in PLAN]
    assert all(n.subnet_of(BLOCK) for n in nets)
    assert not any(a.overlaps(b) for i, a in enumerate(nets) for b in nets[i + 1:])
    assert all(len(p["hl"]) >= p["hosts"] for p in PLAN)
    assert NET["R5"]["net"].prefixlen <= 29
    for i in range(4):
        assert len([l for l in rt_full(i) if l.startswith("ip route")]) == 6
    assert all(any(v[1] == f"TRUNK Router{i}" for v in PORTS.values()) for i in range(4))


if __name__ == "__main__":
    selfcheck()
    a = sys.argv[1:] or ["plan"]
    {"plan": plan, "boot": lambda: boot(*a[1:2]), "push": lambda: push(a[1:]),
     "hosts": lambda: hosts(*a[1:3]), "pc": lambda: pc(*a[1:3]), "tabla": tabla,
     "perfiles": lambda: perfiles(*a[1:3]), "verificar": lambda: verificar(*a[1:2])}[a[0]]()
