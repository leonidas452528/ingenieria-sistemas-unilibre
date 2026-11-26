#!/usr/bin/env python3
"""PDF aparte con el cableado físico y el orden de configuración.  python3 conexiones.py"""
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import cm
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer
import g4
from informe import H1, H2, P, code, footer, tbl


HW = {"SW-G4": "Catalyst 3560", "SW0-1": "2960-S 48 p.", "SW2-3": "2960 24TT"}


def where(port):
    sw, p = g4.phys(port)
    return sw, p


def per_machine():
    rows = []
    for i in range(4):
        sw, tp = where(next(q for q, v in g4.PORTS.items() if v[1] == f"TRUNK Router{i}"))
        transit = next(q for q, v in g4.PORTS.items() if v[1] == f"TRANSITO Router{i} {g4.TRANSIT_S}")
        rows += [[f"Router{i}", g4.TRUNK_S, f"{sw} {tp} (trunk)", "Siempre"],
                 ["", g4.TRANSIT_S, f"SW-G4 {transit} (tránsito R5)", "Siempre"],
                 ["", "CONSOLE", "Consola de la laptop", "Solo configuración inicial (ya hecha)"]]
    rows += [["SW-G4 (3560) = Central (Cluster1)", "Fa0/21 · 22 · 23 · 24", f"{g4.TRANSIT_S} de Router0 · 1 · 2 · 3", "Siempre"],
             ["", "Fa0/20", "Laptop (gestión)", "Para push, hosts up y telnet"],
             ["", "Fa0/1 – Fa0/19", "Libres", "—"],
             ["", "CONSOLE", "Consola de la laptop", "Solo configuración inicial (ya hecha)"]]
    for k, (name, _, blocks, trunks, short, *_) in enumerate(g4.ACC):
        roles = " + ".join(f"Switch{r}" for r in trunks)
        first = True
        for r, n in trunks.items():
            vl = ",".join(str(v) for v in sorted(p["vlan"] for p in g4.PLAN if p["rt"] == r))
            rows.append([f"{name} ({HW[name]}) = {roles}" if first else "", f"{short}{n}",
                         f"{g4.TRUNK_S} de Router{r} (trunk {vl})", "Siempre"])
            first = False
        for v, ports in blocks.items():
            srv = {310: f" ({short}{ports[0]} = servidor HTTP)", 350: f" ({short}{ports[0]} = servidor DNS)"}.get(v, "")
            rows.append(["", f"{short}{ports[0]}–{ports[-1]}", f"PCs VLAN {v}{srv}", "Cuando se usen"])
        rows.append(["", "CONSOLE (USB mini-B)" if short.startswith("Gi") else "CONSOLE (RJ-45)",
                     "Laptop /dev/ttyACM0" if short.startswith("Gi") else "Laptop /dev/ttyUSB0 (rollover)",
                     "Solo configuración inicial (ya hecha)"])
    rows += [["Laptop (Linux)", "Ethernet", "SW-G4 Fa0/20, o el puerto access de la VLAN de prueba",
              "Fa0/20: sudo python3 g4.py hosts up · access: nmcli con up PC-Rx"],
             ["", "USB", "Adaptador de consola", "Solo para configurar por consola"],
             ["PC Windows", "Ethernet", "Puerto access de la VLAN pedida (tabla 2)",
              "IP estática de esa fila + DNS 172.16.4.2"]]
    return rows


def build(out="Conexiones_G4.pdf"):
    s = [Paragraph("Examen G4 · Conexiones físicas y puesta en marcha", H1),
         P(f"<b>Equipos:</b> 4 routers Cisco 2811 (Router0–Router3) y 3 switches físicos para los 5 del enunciado. "
           "<b>SW-G4</b> (Catalyst 3560) = switch <b>Central</b> (Cluster1, red de tránsito R5, puertos Fa0/21–24). "
           "<b>SW0-1</b> (2960-S #1) partido a la mitad: puertos 1–24 = <b>Switch0</b> y 25–48 = <b>Switch1</b>. "
           "<b>SW2-3</b> (Catalyst 2960 de 24 puertos) partido a la mitad: Fa0/1–12 = <b>Switch2</b> y Fa0/13–24 = "
           "<b>Switch3</b>. "
           "Como en el enunciado, cada switch de acceso solo se conecta a su router; los switches no se conectan "
           "entre sí."),
         Paragraph("1. Cables de red (todos directos / straight-through)", H2)]
    rows = [["#", "Desde", "Puerto", "Hasta", "Puerto", "Para qué"]]
    k = 0
    for i in range(4):
        trunk = next(q for q, v in g4.PORTS.items() if v[1] == f"TRUNK Router{i}")
        transit = next(q for q, v in g4.PORTS.items() if v[1] == f"TRANSITO Router{i} {g4.TRANSIT_S}")
        vl = ",".join(map(str, g4.PORTS[trunk][2]))
        sw, tp = where(trunk)
        k += 1; rows.append([k, f"Router{i}", g4.TRUNK_S, sw, tp, f"Trunk 802.1Q a Switch{i}, VLAN {vl}"])
        k += 1; rows.append([k, f"Router{i}", g4.TRANSIT_S, "SW-G4", transit, f"Tránsito R5 ({g4.RT_IP[i]})"])
    k += 1; rows.append([k, "Laptop", "Ethernet", "SW-G4", "Fa0/20", "Gestión (telnet, push) · opcional"])
    s += [tbl(rows, [0.8 * cm, 2.2 * cm, 1.8 * cm, 1.9 * cm, 2 * cm, 7.7 * cm]), Spacer(1, 6),
          P(f"En el router, <b>{g4.TRUNK_S}</b> y <b>{g4.TRANSIT_S}</b> son los dos puertos Ethernet integrados "
            "(rotulados FE 0/0 y FE 0/1). Al conectar cada cable, el LED del puerto del switch debe quedar verde; "
            "en ámbar unos 30 s es normal (spanning-tree)."),
          Paragraph("1b. Conexiones por máquina", H2),
          tbl([["Máquina", "Puerto", "Va a", "Cuándo"]] + per_machine(),
              [2.6 * cm, 2.6 * cm, 6.2 * cm, 5 * cm]),
          Paragraph("2. PCs de prueba (opcional, moviendo el cable)", H2),
          tbl([["Switch", "Puerto", "VLAN", "Hostname", "IP / prefijo", "Gateway"]] +
              [[*where(r["port"]), r["vlan"], r["host"], f"{r['ip']}/{r['net'].prefixlen}", r["gw"]]
               for r in g4.pc_table()],
              [1.8 * cm, 2 * cm, 1.3 * cm, 2.6 * cm, 3.8 * cm, 3 * cm]),
          Spacer(1, 4),
          P("DNS en todos: " + str(g4.DNS_IP) + ". Comandos de Windows y Linux en la sección 11 del informe."),
          Paragraph("3. Consola: una sola vez por equipo", H2),
          P("Los equipos están en blanco: no tienen IP ni contraseña, así que la única forma de entrar es la consola. "
            "<b>Hay que conectar el cable de consola una vez a cada uno de los 7 equipos</b>; no hay forma de "
            "evitarlo. En esa única pasada, el script deja cada equipo <b>con su configuración completa y guardada</b>, "
            "con usuario y contraseña <b>cisco/cisco</b> y telnet activado. Desde ahí, todo se hace por red desde "
            "la laptop, sin volver a mover el cable de consola."),
          tbl([["Equipo", "Cable de consola", "Puerto en la laptop"],
               ["Routers 2811, 3560 y 2960 24TT", "Rollover azul RJ-45 + adaptador USB-serie (FTDI)", "/dev/ttyUSB0"],
               ["SW0-1 (2960-S)", "USB mini-B del switch", "/dev/ttyACM0"]],
              [4 * cm, 8 * cm, 4.4 * cm]),
          Paragraph("4. Orden de puesta en marcha", H2),
          code("# 0) Cablear según la tabla 1 y prender todo. Cerrar minicom.\n"
               "cd ~/redes_g4\n"
               "python3 g4.py boot              # uno por uno: SW-G4, Router0..3, SW0-1 (USB: /dev/ttyACM0), SW2-3\n"
               "                                #   conectas la consola donde diga y das ENTER (~1-2 min c/u)\n"
               "sudo python3 g4.py hosts up     # laptop en SW-G4 Fa0/20: gestión 172.16.5.38 + ruta a todas las redes\n"
               "python3 g4.py push              # todo por telnet: reaplica, guarda y deja evidencias/\n"
               "python3 g4.py plan && python3 informe.py   # regenera configs e informe con las interfaces reales"),
          P("<b>Si un equipo pregunta algo al arrancar,</b> el script lo responde solo: <i>no</i> al diálogo "
            "inicial y ENTER al autoinstall. Si muestra una línea <i>!! … % Invalid input</i>, ese comando no "
            "existe en ese IOS; anótala y avísame."),
          Paragraph("5. Comprobación rápida por telnet (sin cable de consola)", H2),
          tbl([["Equipo", "Telnet", "Debe mostrar"]] +
              [["SW-G4", f"telnet {g4.SW_IP}", "show vlan brief: VLAN 300 en Fa0/21–24"]] +
              [[f"Router{i}", f"telnet {g4.RT_IP[i]}", "show ip route: 2 LAN conectadas + 6 rutas S"]
               for i in range(4)] +
              [[g4.ACC[a][0], f"telnet {g4.acc_ip(a)[0]}", "show vlan brief · show interfaces trunk"]
               for a in range(2)],
              [2.4 * cm, 4.2 * cm, 9.8 * cm]),
          P("Usuario <b>cisco</b>, contraseña <b>cisco</b>. Para saltar de un equipo a otro sin salir: desde "
            f"cualquier router, <i>telnet {g4.RT_IP[1]}</i>, etc.; con <i>exit</i> se vuelve.")]
    SimpleDocTemplate(out, pagesize=letter, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.8 * cm,
                      bottomMargin=1.8 * cm, title="Conexiones G4").build(s, onFirstPage=footer, onLaterPages=footer)
    print(out)


if __name__ == "__main__":
    build()
