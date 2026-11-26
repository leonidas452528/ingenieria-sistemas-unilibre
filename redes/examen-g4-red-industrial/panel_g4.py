#!/usr/bin/env python3
"""Panel G4: cambia de perfil (nmcli), dice dónde conectar el cable, hace ping y marca lo verificado.
   python3 panel_g4.py        Registro: evidencias/panel_registro.txt"""
import os, queue, re, subprocess, threading, time, tkinter as tk
from tkinter import ttk
import g4

NIC = "enp44s0"
HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "evidencias", "panel_registro.txt")
HTTP_SCRIPT = os.path.join(HERE, "windows_servidor", "servidor_g4.py")
C = dict(bg="#0f172a", card="#1e293b", fg="#e2e8f0", dim="#94a3b8", ok="#22c55e", bad="#ef4444",
         warn="#f59e0b", acc="#38bdf8", mono=("DejaVu Sans Mono", 9), font=("DejaVu Sans", 10))


def log(msg):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a") as f:
        f.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {msg}\n")


def run(cmd, timeout=30):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return r.returncode, (r.stdout + r.stderr).strip()


def targets(r):
    """Qué probar desde ese perfil: su gateway, un gateway de otro router y los dos servidores."""
    own_rt = next(p["rt"] for p in g4.PLAN if p["vlan"] == r["vlan"])
    remote = next(p for p in g4.PLAN if p["vlan"] and p["rt"] == (own_rt + 2) % 4)
    t = [("gateway propio", str(r["gw"])), (f"gateway de Router{remote['rt']} (VLAN {remote['vlan']})", str(remote["hl"][0]))]
    if r["host"] != "SRV-DNS":
        t.append(("servidor DNS", str(g4.DNS_IP)))
    if r["host"] != "SRV-HTTP":
        t.append(("servidor HTTP", str(g4.HTTP_IP)))
    return t


def http_running():
    _, out = run(["ss", "-ltnH", "sport = :80"])
    return bool(out.strip())


class Panel(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Panel G4 · Red industrial e IoT")
        self.configure(bg=C["bg"])
        self.geometry("1280x640")
        st = ttk.Style(self)
        st.theme_use("clam")
        st.configure("TButton", font=C["font"], padding=5)
        st.configure("Act.TButton", background="#0ea5e9", foreground="white")
        st.map("Act.TButton", background=[("active", "#0284c7")])
        st.configure("On.TButton", background=C["ok"], foreground="#052e16")
        st.configure("Ping.TButton", background="#6366f1", foreground="white")
        st.map("Ping.TButton", background=[("active", "#4f46e5")])

        top = tk.Frame(self, bg=C["bg"])
        top.pack(fill="x", padx=16, pady=(14, 4))
        tk.Label(top, text="Examen G4 · Panel de PCs de prueba", bg=C["bg"], fg=C["fg"],
                 font=("DejaVu Sans", 16, "bold")).pack(side="left")
        self.status = tk.Label(top, bg=C["bg"], fg=C["dim"], font=C["font"])
        self.status.pack(side="right")
        self.banner = tk.Label(self, bg=C["warn"], fg="#1c1917", font=("DejaVu Sans", 10, "bold"), anchor="w")

        head = tk.Frame(self, bg=C["bg"])
        head.pack(fill="x", padx=16)
        for col, (txt, w) in enumerate([("Perfil", 13), ("Configuración y comando", 58), ("Conectar el cable en", 22),
                                        ("Prueba", 8), ("Verificado", 22)]):
            tk.Label(head, text=txt, width=w, anchor="w", bg=C["bg"], fg=C["dim"],
                     font=("DejaVu Sans", 9, "bold")).grid(row=0, column=col, padx=4)

        body = tk.Frame(self, bg=C["bg"])
        body.pack(fill="both", expand=True, padx=16, pady=4)
        self.rows = {}
        for i, r in enumerate(g4.pc_table()):
            self.add_row(body, i, r)

        foot = tk.Frame(self, bg=C["bg"])
        foot.pack(fill="x", padx=16, pady=8)
        ttk.Button(foot, text="Desactivar perfil", command=self.down).pack(side="left")
        ttk.Button(foot, text="Probar todos los switches y routers", command=self.ping_infra).pack(side="left", padx=8)
        self.http_btn = ttk.Button(foot, text="▶ Iniciar servidor HTTP", command=self.toggle_http)
        self.http_btn.pack(side="left", padx=8)
        self.http_lbl = tk.Label(foot, bg=C["bg"], font=("DejaVu Sans", 9, "bold"))
        self.http_lbl.pack(side="left")
        tk.Label(foot, text=f"Registro: {LOG}", bg=C["bg"], fg=C["dim"], font=("DejaVu Sans", 8)).pack(side="right")
        log("=== panel abierto ===")
        self.refresh()

    def add_row(self, parent, i, r):
        card = tk.Frame(parent, bg=C["card"], highlightthickness=1, highlightbackground="#334155")
        card.grid(row=i, column=0, sticky="ew", pady=2)
        parent.columnconfigure(0, weight=1)
        btn = ttk.Button(card, text=r["host"], width=11, style="Act.TButton", command=lambda: self.activate(r))
        btn.grid(row=0, column=0, padx=6, pady=6)
        cfg = (f"IP {r['ip']}/{r['net'].prefixlen} ({r['net'].netmask})  GW {r['gw']}  DNS {g4.DNS_IP}\n"
               f"$ nmcli con up {r['host']}      $ sudo hostnamectl set-hostname {r['host']}")
        tk.Label(card, text=cfg, width=72, anchor="w", justify="left", bg=C["card"], fg=C["fg"],
                 font=C["mono"]).grid(row=0, column=1, padx=4)
        sw, port = g4.phys(r["port"])
        tk.Label(card, text=f"{sw}  {port}\nVLAN {r['vlan']}", width=20, anchor="w", justify="left", bg=C["card"],
                 fg=C["acc"], font=("DejaVu Sans", 10, "bold")).grid(row=0, column=2, padx=4)
        ttk.Button(card, text="Ping", width=6, style="Ping.TButton",
                   command=lambda: self.ping_window(r)).grid(row=0, column=3, padx=6)
        ver = tk.Label(card, text="— sin probar", width=24, anchor="w", bg=C["card"], fg=C["dim"],
                       font=("DejaVu Sans", 10, "bold"))
        ver.grid(row=0, column=4, padx=4)
        self.rows[r["host"]] = (btn, ver)

    # ---------- estado ----------
    def refresh(self):
        carrier = open(f"/sys/class/net/{NIC}/carrier").read().strip() if os.path.exists(f"/sys/class/net/{NIC}") else "0"
        _, act = run(["nmcli", "-t", "-f", "NAME,DEVICE", "con", "show", "--active"])
        active = next((l.split(":")[0] for l in act.splitlines() if l.endswith(f":{NIC}")), None)
        self.status.config(text=f"Cable {NIC}: {'conectado' if carrier == '1' else 'SIN ENLACE'}  ·  "
                                f"Perfil activo: {active or 'ninguno'}",
                           fg=C["ok"] if carrier == "1" and active else C["warn"])
        for host, (btn, _) in self.rows.items():
            btn.configure(style="On.TButton" if host == active else "Act.TButton")
        if http_running():
            self.http_btn.config(text="■ Detener servidor HTTP")
            ok = active == "SRV-HTTP"
            self.http_lbl.config(text="HTTP activo en esta laptop" + ("" if ok else " · activa el perfil SRV-HTTP"),
                                 fg=C["ok"] if ok else C["warn"])
        else:
            self.http_btn.config(text="▶ Iniciar servidor HTTP")
            self.http_lbl.config(text="HTTP detenido", fg=C["dim"])
        if os.path.exists(f"/sys/class/net/{NIC}.{g4.VLAN_R5}"):
            self.banner.config(text="  ⚠ Está activa la gestión por trunk (enp44s0.300), que choca con los perfiles. "
                                    "Ejecuta en una terminal:  sudo python3 g4.py hosts down")
            self.banner.pack(fill="x", padx=16, pady=4, after=self.status.master)
        else:
            self.banner.pack_forget()
        self.after(3000, self.refresh)

    def activate(self, r):
        code, out = run(["nmcli", "con", "up", r["host"]], 40)
        sw, port = g4.phys(r["port"])
        log(f"ACTIVAR {r['host']} ({r['ip']}, cable en {sw} {port}) -> {'OK' if code == 0 else 'ERROR'}: {out}")
        self.rows[r["host"]][1].config(text="perfil activo · falta ping" if code == 0 else "error al activar",
                                       fg=C["warn"] if code == 0 else C["bad"])
        self.refresh()

    def down(self):
        _, act = run(["nmcli", "-t", "-f", "NAME,DEVICE", "con", "show", "--active"])
        for l in act.splitlines():
            if l.endswith(f":{NIC}"):
                run(["nmcli", "con", "down", l.split(":")[0]])
                log(f"DESACTIVAR {l.split(':')[0]}")
        self.refresh()

    def toggle_http(self):
        """Inicia o detiene el servidor web (puerto 80 = root): pkexec pide la contraseña en una ventana."""
        if http_running():
            subprocess.Popen(["pkexec", "pkill", "-f", "servidor_g4.py http"])
            log("HTTP: detener servidor (pkexec)")
        else:
            subprocess.Popen(["pkexec", "/usr/bin/python3", "-I", HTTP_SCRIPT, "http"],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            log("HTTP: iniciar servidor en el puerto 80 (pkexec)")
        self.after(4000, self.refresh)

    # ---------- ping en otra ventana ----------
    def console(self, title):
        w = tk.Toplevel(self)
        w.title(title)
        w.configure(bg=C["bg"])
        w.geometry("760x480")
        txt = tk.Text(w, bg="#020617", fg=C["fg"], font=C["mono"], insertbackground=C["fg"])
        txt.pack(fill="both", expand=True, padx=8, pady=8)
        for tag, color in (("ok", C["ok"]), ("bad", C["bad"]), ("h", C["acc"])):
            txt.tag_config(tag, foreground=color)
        return txt

    def stream(self, txt, jobs, done):
        """jobs: [(titulo, ip)]. Corre ping en un hilo y va pintando en la ventana."""
        q = queue.Queue()

        def worker():
            results = []
            for name, ip in jobs:
                q.put((f"\n▶ {name}: ping {ip}\n", "h"))
                p = subprocess.Popen(["ping", "-c", "4", "-W", "1", ip], stdout=subprocess.PIPE,
                                     stderr=subprocess.STDOUT, text=True)
                out = ""
                for line in p.stdout:
                    out += line
                    q.put((line, None))
                p.wait()
                m = re.search(r"(\d+)% packet loss", out)
                ok = bool(m) and int(m.group(1)) < 100
                results.append((name, ip, ok, m.group(1) if m else "?"))
                q.put((f"  {'✔ responde' if ok else '✘ sin respuesta'}\n", "ok" if ok else "bad"))
            q.put(("__fin__", results))

        def pump():
            try:
                while True:
                    item, tag = q.get_nowait()
                    if item == "__fin__":
                        done(tag)
                        return
                    txt.insert("end", item, tag or ())
                    txt.see("end")
            except queue.Empty:
                self.after(100, pump)

        threading.Thread(target=worker, daemon=True).start()
        pump()

    def ping_window(self, r):
        sw, port = g4.phys(r["port"])
        txt = self.console(f"Ping desde {r['host']}")
        txt.insert("end", f"{r['host']} · {r['ip']}/{r['net'].prefixlen} · GW {r['gw']} · cable en {sw} {port}\n", "h")
        _, ips = run(["ip", "-4", "-br", "addr", "show", NIC])
        if str(r["ip"]) not in ips:
            txt.insert("end", f"⚠ La laptop no tiene la IP {r['ip']}: pulsa primero el botón {r['host']}.\n", "bad")
        jobs = targets(r)
        _, ver = self.rows[r["host"]]
        ver.config(text="probando…", fg=C["warn"])

        def done(results):
            net_ok = all(ok for name, _, ok, _ in results if "gateway" in name)
            srv = {name: ok for name, _, ok, _ in results if name.startswith("servidor")}
            label = ("✔ red OK" if net_ok else "✘ falla la red") + "".join(
                f" · {n.split()[1]} {'✔' if ok else '✘'}" for n, ok in srv.items())
            ver.config(text=label, fg=C["ok"] if net_ok else C["bad"])
            nl = ""
            if net_ok:
                code, nl = run(["nslookup", "www.industria.local", str(g4.DNS_IP)], 10)
                txt.insert("end", f"\n▶ nslookup www.industria.local {g4.DNS_IP}\n{nl}\n", "h")
            txt.insert("end", f"\nRESULTADO: {label}\n", "ok" if net_ok else "bad")
            log(f"PING {r['host']} ({r['ip']}, {sw} {port}): " +
                ", ".join(f"{n} {ip} pérdida {loss}% {'OK' if ok else 'FALLA'}" for n, ip, ok, loss in results) +
                f" => {label}" + (f" | nslookup: {' '.join(nl.split())[-120:]}" if nl else ""))

        self.stream(txt, jobs, done)

    def ping_infra(self):
        txt = self.console("Ping a switches, routers y gateways")
        jobs = [(n, str(ip)) for n, ip, *_ in g4.DEVICES] + \
               [(f"GW VLAN {p['vlan']} (Router{p['rt']})", str(p["hl"][0])) for p in g4.PLAN if p["vlan"]]

        def done(results):
            bad = [f"{n} {ip}" for n, ip, ok, _ in results if not ok]
            txt.insert("end", "\nRESULTADO: " + ("todo responde ✔" if not bad else "fallan: " + ", ".join(bad)) + "\n",
                       "ok" if not bad else "bad")
            log("INFRA: " + ", ".join(f"{n} {ip} {'OK' if ok else 'FALLA'}" for n, ip, ok, _ in results))

        self.stream(txt, jobs, done)


if __name__ == "__main__":
    Panel().mainloop()
