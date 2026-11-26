#!/usr/bin/env python3
"""Informe PDF del examen G4, generado desde los datos de g4.py.  python3 informe.py
Si ya existe evidencias/ (salida de 'g4.py push'), se anexa automáticamente."""
import glob, os, subprocess
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Image, PageBreak, Paragraph, Preformatted, SimpleDocTemplate, Spacer, Table,
                                TableStyle, KeepTogether)
import g4
from vlsm_excel import AREA

F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", F + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", F + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVM", F + "DejaVuSansMono.ttf"))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DVB", italic="DV", boldItalic="DVB")
ss = getSampleStyleSheet()
N = ParagraphStyle("n", ss["Normal"], fontName="DV", fontSize=9.5, leading=13.5, spaceAfter=5)
H1 = ParagraphStyle("h1", N, fontName="DVB", fontSize=14, leading=18, spaceBefore=10, spaceAfter=6,
                    textColor=colors.HexColor("#1F4E78"))
H2 = ParagraphStyle("h2", N, fontName="DVB", fontSize=11, leading=14, spaceBefore=6, spaceAfter=4)
CELL = ParagraphStyle("c", N, fontSize=7.8, leading=9.5, spaceAfter=0)
CODE = ParagraphStyle("code", N, fontName="DVM", fontSize=7.2, leading=8.6, backColor=colors.HexColor("#F4F4F4"),
                      borderPadding=4, spaceAfter=8)
P = lambda t: Paragraph(t, N)


def tbl(rows, widths):
    t = Table([[Paragraph(str(c), CELL) for c in r] for r in rows], colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E78")),
                           ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                           ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#999999")),
                           ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#EEF3F8")]),
                           ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    for c in t._cellvalues[0]:
        c.style = ParagraphStyle("hc", CELL, fontName="DVB", textColor=colors.white)
    return t


def code(text):
    return Preformatted(text, CODE)


def subifs(cfg):
    """Bloque de subinterfaces de un router (desde la primera subinterfaz hasta las rutas)."""
    a = next(i for i, l in enumerate(cfg) if l.startswith(f"interface {g4.TRUNK_IF}."))
    b = next(i for i, l in enumerate(cfg) if l.startswith("ip route"))
    return cfg[a:b]


def footer(c, doc):
    c.setFont("DV", 7.5)
    c.setFillColor(colors.grey)
    c.drawString(2 * cm, 1.2 * cm, "Universidad Libre · Redes de Computadores · Examen práctico G4 · Red industrial e IoT")
    c.drawRightString(letter[0] - 2 * cm, 1.2 * cm, f"Página {doc.page}")


def build(out="Informe_Examen_G4_Red_Industrial.pdf"):
    png = "diagrama_logico.png"
    subprocess.run(["soffice", "--headless", "--convert-to", "png", "diagrama_logico.svg"],
                   capture_output=True, check=False)
    plan, net = g4.PLAN, g4.NET
    r5 = net["R5"]
    total = sum(2 ** p["bits"] for p in plan)
    s = []

    # ---------- portada ----------
    s += [Spacer(1, 3 * cm),
          Paragraph("UNIVERSIDAD LIBRE · SECCIONAL CALI", ParagraphStyle("t0", H2, alignment=1)),
          Paragraph("Redes de Computadores · Examen práctico G4 · 2026-2", ParagraphStyle("t1", N, alignment=1)),
          Spacer(1, 1.2 * cm),
          Paragraph("Red industrial e IoT", ParagraphStyle("t", H1, fontSize=24, leading=30, alignment=1)),
          Paragraph("Informe de diseño, implementación y verificación",
                    ParagraphStyle("t2", N, fontSize=12, alignment=1)),
          Spacer(1, 2 * cm),
          tbl([["Dato", ""], ["Grupo", "G4"], ["Integrantes", "Luisa Catalina Aponte Caceres"],
               ["", "Kevin Alejandro Diaz"], ["", "Ana Sofia Muñoz"], ["", "William Andres Ortiz Estrada"],
               ["Docente", "Ing. Esp. Fernando Vélez Varela, MSc"], ["Fecha", "30 de octubre de 2026"]],
              [4 * cm, 9 * cm]),
          PageBreak()]

    # ---------- 1. topología ----------
    s += [Paragraph("1. Topología y adaptación al hardware disponible", H1),
          P("El enunciado especifica cuatro routers Cisco 2901 (Router0–Router3), cuatro switches de acceso "
            "Catalyst 2960 (Switch0–Switch3) y un switch central (R5 / Cluster1), dos servidores (DNS y HTTP) y "
            "equipos terminales de prueba. Cada router atiende dos VLAN por subinterfaces 802.1Q "
            "(Router-on-a-Stick) y se conecta al switch central por una interfaz física de tránsito."),
          P(f"<b>Hardware real del laboratorio:</b> cuatro routers Cisco serie 2800 (modelo {g4.MODEL}, interfaces "
            f"{g4.TRUNK_S} y {g4.TRANSIT_S}, detectadas por consola), un Catalyst 3560 V2 PoE-24, un Catalyst "
            "2960-S de 48 puertos y un Catalyst 2960 de 24 puertos (WS-C2960-24TT-L): tres switches físicos para "
            "los cinco del enunciado."),
          P("<b>Solución:</b> <b>SW-G4</b> (3560) es el <b>switch central</b> (Cluster1): cuatro puertos access en la "
            "VLAN 300 (Fa0/21–24), un dominio de capa 2 sin usuarios dedicado al tránsito R5, al que llegan los "
            f"{g4.TRANSIT_S} de los cuatro routers. Los cuatro switches de acceso salen de partir cada 2960-S a la "
            "mitad: <b>SW0-1</b> (2960-S) = Switch0 (Gi1/0/1–24, trunk Gi1/0/24 a Router0) + Switch1 (Gi1/0/25–48, "
            "trunk Gi1/0/48 a Router1); <b>SW2-3</b> (2960 de 24 puertos) = Switch2 (Fa0/1–12, trunk Fa0/12 a Router2) "
            "+ Switch3 (Fa0/13–24, trunk Fa0/24 a Router3). Cada mitad tiene solo sus dos VLAN y su propio trunk, así que funciona como un switch "
            "independiente. Igual que en el enunciado, cada switch de acceso solo se conecta a su router. Ningún "
            "switch enruta (<i>no ip routing</i>) y ningún gateway de usuario está en una SVI. Los 2960 se "
            f"gestionan con una IP reservada en una VLAN de usuario (SW0-1 {g4.acc_ip(0)[0]} en VLAN 340, SW2-3 "
            "172.16.5.29 en VLAN 380) e <i>ip default-gateway</i>, sin VLAN de gestión adicional."),
          P("<b>Equipos terminales:</b> un PC con Windows y la laptop Linux se mueven al puerto access de la VLAN "
            "que se quiera probar (sección 11). Servidor HTTP en SW0-1 Gi1/0/1 y servidor DNS en SW2-3 Fa0/1."),
          Paragraph("Diagrama lógico", H2)]
    if os.path.exists(png):
        s.append(Image(png, width=17.5 * cm, height=17.5 * cm * 960 / 1600))
    s.append(PageBreak())

    # ---------- 2. bloque ----------
    s += [Paragraph("2. Selección y justificación del bloque IPv4", H1),
          P(f"Las nueve redes, redondeadas cada una a potencia de 2 (requerimiento + red + broadcast), suman "
            f"<b>{total} direcciones</b>. La menor potencia de 2 que las contiene es 2<super>11</super> = 2048, es decir "
            f"un bloque <b>/21</b>. Se elige <b>{g4.BLOCK}</b> (rango 172.16.0.0 – 172.16.7.255):"),
          P("• Pertenece al espacio privado 172.16.0.0/12 (RFC 1918, histórica clase B).<br/>"
            "• Es el bloque contenedor mínimo práctico: un /22 (1024) no alcanza para 1320.<br/>"
            f"• Ocupación {total}/2048 = {total / 2048:.1%}; quedan {2048 - total} direcciones para crecimiento "
            "(172.16.5.40 en adelante).<br/>"
            "• No coincide con el direccionamiento de la imagen de referencia, que solo indica el cableado.<br/>"
            "• Se asigna de mayor a menor (VLSM): cada subred queda alineada a su tamaño y no hay solapamientos."),
          Paragraph("Método de cálculo (ejemplo R1, 50 hosts)", H2),
          P("n = ⌈log<sub>2</sub>(50 + 2)⌉ = 6 → 2<super>6</super> = 64 direcciones, 62 útiles ≥ 50 → prefijo "
            "32 − 6 = /26 → máscara 255.255.255.192 (último octeto 11000000). Las direcciones del gateway y del "
            "servidor cuentan dentro de los 50. Para R5 (4 routers) n = 3 → /29, con 6 útiles."),
          Paragraph("3. Tabla VLSM", H1),
          P("La hoja <i>VLSM_G4.xlsx</i> tiene estas mismas filas calculadas con fórmulas (LOG, ROUNDUP, DEC2BIN, "
            "INT y MOD sobre un desplazamiento acumulado)."),
          tbl([["Red", "Área", "VLAN", "Hosts", "n", "2^n", "2^n−2", "Prefijo", "Máscara", "Últ. octeto"]] +
              [[p["name"], AREA[p["name"]], p["vlan"] or "—", p["hosts"], p["bits"], 2 ** p["bits"],
                2 ** p["bits"] - 2, f"/{p['net'].prefixlen}", p["net"].netmask,
                format(int(str(p["net"].netmask).split(".")[3]), "08b")] for p in plan],
              [1 * cm, 3.4 * cm, 1.1 * cm, 1.2 * cm, 0.8 * cm, 1.1 * cm, 1.3 * cm, 1.4 * cm, 2.8 * cm, 2 * cm]),
          Spacer(1, 8),
          tbl([["Red", "Dirección de red", "Primer host", "Último host", "Broadcast", "Gateway"]] +
              [[p["name"], p["net"], p["hl"][0], p["hl"][-1], p["net"].broadcast_address,
                "—(tránsito)" if p["name"] == "R5" else p["hl"][0]] for p in plan],
              [1.2 * cm, 3.2 * cm, 3 * cm, 3 * cm, 3 * cm, 3 * cm]),
          Spacer(1, 6),
          P(f"<b>Direcciones reservadas:</b> servidor HTTP {g4.HTTP_IP} (R1), servidor DNS {g4.DNS_IP} (R6). "
            f"En R5: Router0–Router3 = {', '.join(map(str, g4.RT_IP))}; SVI de gestión del switch central {g4.SW_IP}; "
            f"laptop de gestión {g4.LAPTOP_IP}. Gestión de los 2960: SW0-1 {g4.acc_ip(0)[0]} (R4) y SW2-3 "
            f"{g4.acc_ip(1)[0]} (R9). PCs de prueba: red + 10.")]

    # ---------- 4. VLAN y puertos ----------
    s += [Paragraph("4. VLAN y asignación de puertos", H1),
          P("Las ocho VLAN de usuario viven en los 2960-S (310–340 en SW0-1, 350–380 en SW2-3), cada par en su "
            "mitad del switch. El switch central solo tiene la VLAN 300 (tránsito R5, sin usuarios); su SVI Vlan300 "
            "sirve para gestionarlo y no es gateway de ninguna LAN. Cada bloque access tiene 4 puertos por VLAN."),
          tbl([["VLAN", "Nombre / red", "Router", "Puertos access", "Trunk"]] +
              [[p["vlan"], f"{p['name']} {AREA[p['name']]}", f"Router{p['rt']}",
                ", ".join(q for q, v in g4.PORTS.items() if v[2] == p["vlan"]),
                ", ".join(q for q, v in g4.PORTS.items() if isinstance(v[2], list) and p["vlan"] in v[2])]
               for p in plan if p["vlan"]] +
              [[300, "TRANSITO_R5 (sin usuarios)", f"todos ({g4.TRANSIT_S})", "Fa0/21–Fa0/24", "Fa0/20"]],
              [1.3 * cm, 4.5 * cm, 2.2 * cm, 3.5 * cm, 4 * cm]),
          Spacer(1, 8), Paragraph("Correspondencia de puertos físicos de los tres switches", H2),
          tbl([["Puerto", "Switch del enunciado", "Conecta a", "Modo", "VLAN"]] +
              [[q, vs, use, "trunk 802.1Q" if isinstance(v, list) else "access",
                ",".join(map(str, v)) if isinstance(v, list) else v] for q, (vs, use, v) in g4.PORTS.items()],
              [1.6 * cm, 3 * cm, 5.4 * cm, 2.4 * cm, 4.6 * cm]),
          PageBreak()]

    # ---------- 5. 802.1Q ----------
    ti = g4.TRUNK_S
    s += [Paragraph("5. IEEE 802.1Q y subinterfaces (Router-on-a-Stick)", H1),
          P("Cada router tiene su interfaz " + ti + " en trunk hacia su switch de acceso y dos subinterfaces con "
            "<i>encapsulation dot1Q</i>. Cada subinterfaz es el gateway calculado de su VLAN. En los 2960-S el trunk "
            "es 802.1Q por defecto (<i>switchport mode trunk</i>); se restringen las VLAN permitidas a las dos del "
            "router y se desactiva DTP con <i>nonegotiate</i>."),
          tbl([["Router", "Subinterfaz", "VLAN", "IP / máscara (gateway)", "Trunk (switch y puerto)"]] +
              [[f"Router{p['rt']}", f"{ti}.{p['vlan']}", p["vlan"], f"{p['hl'][0]} {p['net'].netmask}",
                next(q for q, v in g4.PORTS.items() if v[1] == f"TRUNK Router{p['rt']}")]
               for p in sorted((p for p in plan if p["vlan"]), key=lambda p: (p["rt"], p["vlan"]))],
              [2 * cm, 3 * cm, 1.4 * cm, 6 * cm, 3 * cm]),
          Spacer(1, 6), code("\n".join(subifs(g4.rt_full(0)))),

          # ---------- 6. R5 y rutas ----------
          Paragraph("6. Red R5 y rutas estáticas", H1),
          P(f"Las cuatro interfaces {g4.TRANSIT_IF.replace('GigabitEthernet', 'Gi')} se conectan al switch central "
            f"(Fa0/21–Fa0/24, VLAN 300) en una red compartida, {r5['net']}. Cada router conoce sus dos LAN como "
            "conectadas y tiene seis rutas estáticas hacia las LAN remotas. El siguiente salto es la IP de tránsito "
            "del router dueño de cada red: es directamente alcanzable y las rutas de retorno quedan simétricas. No se usa RIP, OSPF "
            "ni EIGRP.")]
    for i in range(4):
        routes = [l.split()[2:] for l in g4.rt_full(i) if l.startswith("ip route")]
        owner = {str(ip): f"Router{k}" for k, ip in enumerate(g4.RT_IP)}
        name = {str(p["net"].network_address): p["name"] for p in plan}
        s.append(KeepTogether([Paragraph(f"Router{i} — tránsito {g4.RT_IP[i]}", H2),
                               tbl([["Destino", "Máscara", "Siguiente salto", "Red / vía"]] +
                                   [[d, m, nh, f"{name[d]} vía {owner[nh]}"] for d, m, nh in routes],
                                   [3.4 * cm, 3.6 * cm, 3.4 * cm, 4 * cm])]))
    s.append(PageBreak())

    # ---------- 7. DNS / HTTP ----------
    s += [Paragraph("7. Servidores DNS y HTTP", H1),
          tbl([["Servidor", "Red / VLAN", "IP / máscara", "Gateway", "DNS", "Switch y puerto"],
               ["HTTP", "R1 / 310", f"{g4.HTTP_IP} {net['R1']['net'].netmask}", net["R1"]["hl"][0], g4.DNS_IP,
                "SW0-1 Gi1/0/1"],
               ["DNS", "R6 / 350", f"{g4.DNS_IP} {net['R6']['net'].netmask}", net["R6"]["hl"][0], g4.DNS_IP,
                "SW2-3 Fa0/1"]],
              [1.6 * cm, 2 * cm, 4.4 * cm, 2.4 * cm, 2.2 * cm, 3.6 * cm]),
          Spacer(1, 6),
          P(f"<b>Zona:</b> industria.local; registro A <b>www.industria.local → {g4.HTTP_IP}</b>. Se implementa con "
            "dnsmasq; la página HTTP identifica al grupo y a la red, con Python http.server."),
          code(f"# DNS (R6)\ndnsmasq --no-resolv --no-hosts -z -i <iface> --address=/www.industria.local/{g4.HTTP_IP}\n"
               f"# HTTP (R1)\npython3 -m http.server 80 --directory web/   # index.html: Grupo G4 · R1 Supervisión"),

          # ---------- 8. procedimiento ----------
          Paragraph("8. Programación Cisco IOS: procedimiento", H1),
          P("Todo se configura por CLI. Para no mover el cable de consola en cada paso, el script <i>g4.py</i> trabaja "
            "en dos fases:"),
          P("<b>Fase 1, consola (una vez por equipo):</b> <i>python3 g4.py boot</i> se comunica por el cable de consola "
            "(9600 8N1; los 2960-S por su USB mini-B) y deja cada equipo con su <b>configuración completa</b>: "
            "hostname, usuario <i>cisco</i> privilegio 15, <i>enable secret</i>, telnet en las líneas vty, VLAN, "
            "trunks, subinterfaces y rutas. En los routers detecta solo los nombres de las interfaces. Guarda con "
            "<i>write memory</i> (running-config → startup-config).<br/>"
            "<b>Fase 2, red:</b> la laptop se conecta al central (Fa0/20) y <i>sudo python3 g4.py hosts up</i> le da "
            "la IP de gestión 172.16.5.38 y una ruta a todas las redes por Router0. <i>python3 g4.py push</i> entra "
            "por telnet a los 7 equipos, reaplica y guarda la configuración, y deja las salidas de verificación y los "
            "ping en <i>evidencias/</i>."),
          Paragraph("9. Verificación", H1),
          tbl([["Prueba", "Comando", "Resultado esperado"],
               ["VLAN", "show vlan brief", "SW0-1: 310–340 · SW2-3: 350–380 · SW-G4: 300 en Fa0/21–24"],
               ["Trunk", "show interfaces trunk", "SW0-1: Gi1/0/24 y Gi1/0/48 · SW2-3: Fa0/12 y Fa0/24 · en 802.1q con sus 2 VLAN"],
               ["Subinterfaces", "show ip interface brief", f"{g4.TRUNK_S}.x y {g4.TRANSIT_S} up/up con las IP del plan"],
               ["Rutas", "show ip route", "2 LAN + R5 conectadas (C/L) y 6 rutas S"],
               ["Ping entre redes", "PC-R9: ping 172.16.0.10 (PC-R2)", "Respuesta a través de Router3 → R5 → Router0"],
               ["DNS", "nslookup www.industria.local", f"Server {g4.DNS_IP} · Address: {g4.HTTP_IP}"],
               ["HTTP", "navegador o curl: http://www.industria.local", "Página «Grupo G4 · R1 Supervisión»"],
               ["Camino", "PC-R2: tracert / traceroute -n 172.16.3.138",
                "172.16.0.1 → 172.16.5.36 (Router3) → 172.16.3.138"],
               ["Guardado", "show startup-config", "Igual a running-config"]],
              [2.6 * cm, 6.4 * cm, 7.4 * cm]),
          PageBreak(),

          # ---------- 10. sustentación ----------
          Paragraph("10. Sustentación: modificaciones en vivo", H1),
          Paragraph("a) Cambiar un puerto de VLAN (PC de R8 a R9) y restaurar", H2),
          code("SW2-3# configure terminal\nSW2-3(config)# interface FastEthernet0/13\n"
               "SW2-3(config-if)# switchport access vlan 380\nSW2-3(config-if)# end\nSW2-3# show vlan brief"
               "          ! Fa0/13 aparece en VLAN 380\n! el PC debe tomar IP de R9 (172.16.5.x/27, gw 172.16.5.1)\n"
               "! restaurar:\nSW2-3(config)# interface FastEthernet0/13\nSW2-3(config-if)# switchport access vlan 370"),
          Paragraph("b) Ruta estática errónea y corrección", H2),
          code("Router0(config)# no ip route 172.16.2.0 255.255.255.0 172.16.5.35\n"
               "Router0(config)# ip route 172.16.2.0 255.255.255.0 172.16.5.36   ! error: R7 es de Router2\n"
               "Router0# ping 172.16.2.1            ! falla / va a Router3\n"
               "Router0# show ip route static       ! se detecta el siguiente salto incorrecto\n"
               "Router0(config)# no ip route 172.16.2.0 255.255.255.0 172.16.5.36\n"
               "Router0(config)# ip route 172.16.2.0 255.255.255.0 172.16.5.35\n"
               "Router0# ping 172.16.2.1            ! !!!!! restaurado\nRouter0# write memory"),
          Paragraph("c) Modificación real del docente (30/10) y cómo se restauró", H2),
          P("<b>Cambio:</b> en SW0-1 el docente agregó una SVI por VLAN y la guardó: Vlan310 = <b>172.16.4.130</b> "
            "(la misma IP del servidor HTTP), Vlan320 = 172.16.0.3, Vlan330 = 172.16.3.2, y movió la gestión a "
            "Vlan340 = 172.16.4.194.<br/>"
            "<b>Síntomas:</b> el perfil SRV-HTTP no se activaba (NetworkManager: «la IP 172.16.4.130 ya está en uso "
            "por 6C:9C:ED:F0:E6:42») y http://www.industria.local pedía usuario y contraseña (respuesta 401, "
            "<i>Server: cisco-IOS</i>: era la página de administración del switch, no el servidor).<br/>"
            "<b>Diagnóstico:</b> el MAC del conflicto era del propio SW0-1; <i>show ip interface brief</i> en el switch "
            "mostró la SVI Vlan310 con 172.16.4.130 (dirección duplicada en la VLAN 310).<br/>"
            "<b>Restauración:</b> se respetaron las SVI del docente y solo se resolvió el duplicado: Vlan310 → "
            "172.16.4.189 (libre en R1), <i>write memory</i>, y en Router0 <i>clear ip arp 172.16.4.130</i> para borrar "
            "la entrada ARP que apuntaba al switch. Resultado: SRV-HTTP activo, el DNS responde 172.16.4.130 y la "
            "página carga por nombre."),
          code("SW0-1(config)# interface Vlan310\nSW0-1(config-if)# ip address 172.16.4.189 255.255.255.192\n"
               "SW0-1(config-if)# end\nSW0-1# write memory\nRouter0# clear ip arp 172.16.4.130"),
          Paragraph("d) Preguntas frecuentes", H2),
          P("<b>¿Por qué /21?</b> 1320 direcciones requieren 2<super>11</super>; un /22 (1024) no alcanza. "
            "<b>¿Por qué ordenar de mayor a menor?</b> Así cada subred empieza alineada a su tamaño y no quedan "
            "huecos ni solapamientos. <b>¿Por qué el siguiente salto es la IP de R5?</b> Es la única red "
            "compartida y directamente conectada entre los routers. <b>¿Para qué la VLAN 300?</b> Separa en el mismo "
            "equipo el dominio de capa 2 del switch central de las VLAN de usuario. <b>¿Qué pasa si falta "
            "una ruta de retorno?</b> El ping llega, pero la respuesta no vuelve: el diagnóstico se hace con "
            "<i>show ip route</i> en ambos extremos."),
          PageBreak()]

    # ---------- 12 (va antes del estado). PC físico ----------
    s += [Paragraph("11. PC de pruebas: qué configurar en cada puerto", H1),
          P("Cuando el docente pida una prueba desde una VLAN, solo se mueve el cable del PC al puerto de esa VLAN y "
            "se configura con los datos de su fila. El switch no hace nada más: el puerto access ya está en la "
            "VLAN correcta. La IP del PC es <i>red + 10</i>, para no chocar con gateways, servidores ni gestión."),
          tbl([["Switch y puerto", "VLAN", "Hostname", "IP", "Máscara", "Gateway", "DNS"]] +
              [[" ".join(g4.phys(r["port"])), r["vlan"], r["host"], r["ip"], r["net"].netmask, r["gw"], g4.DNS_IP]
               for r in g4.pc_table()],
              [2.8 * cm, 1.2 * cm, 2 * cm, 2.5 * cm, 3.1 * cm, 2.5 * cm, 2.3 * cm]),
          Paragraph("Configurar el PC", H2),
          P("<b>Laptop Linux:</b> un solo comando deja una terminal que <i>es</i> ese PC, con su hostname, IP, "
            "gateway y DNS. Al escribir <i>exit</i> se deshace todo. El Wi-Fi y el resto de la laptop no cambian."),
          code("sudo python3 g4.py pc r3        # PC-R3 en SW0-1 Gi1/0/25 · también: r1..r9, http, dns\n"
               "PC-R3# ping 172.16.3.1          # su gateway\n"
               "PC-R3# ping 172.16.5.10         # PC-R9 (otra VLAN, otro router)\n"
               "PC-R3# nslookup www.industria.local\nPC-R3# exit\n"
               "python3 g4.py tabla             # muestra esta tabla en la terminal"),
          P("<b>Alternativa en la laptop, con perfiles de red:</b> <i>python3 g4.py perfiles</i> crea una vez un "
            "perfil de NetworkManager por cada fila (PC-R1 … PC-R9, SRV-HTTP, SRV-DNS). Después, al mover el cable, "
            "basta <i>nmcli con up PC-R3</i>; al activar otro se reemplaza el anterior, y <i>nmcli con down</i> "
            "lo suelta. Para los perfiles SRV-*, además se arranca el servicio: <i>sudo python3 -m http.server 80</i> "
            "o <i>sudo dnsmasq -z -i enp44s0 --no-resolv --address=/www.industria.local/172.16.4.130</i>."),
          P("<b>Otros PCs del equipo (Windows o Linux):</b> en la configuración IPv4 estática se ponen los "
            "<b>cuatro datos</b>: IP, máscara, gateway y DNS. Sin gateway solo se alcanza la propia VLAN. Sin DNS "
            "no funcionan nslookup ni el acceso por nombre. Cada PC va a su puerto de la tabla y con una IP "
            "distinta. Para un segundo PC en la misma VLAN se usa red + 11, + 12… y otro puerto del mismo bloque: "
            "cada VLAN tiene 4 puertos access ya configurados (por ejemplo, VLAN 330 = SW0-1 Gi1/0/25–28)."),
          PageBreak(),
          Paragraph("Comandos por PC (Windows y Linux)", H2),
          P("<b>Windows:</b> CMD como administrador; cambiar \"Ethernet\" por el nombre que muestra <i>ipconfig</i>. "
            "Para volver a DHCP: <i>netsh interface ip set address \"Ethernet\" dhcp</i>.<br/>"
            "<b>Linux (NetworkManager):</b> cambiar eth0 por la interfaz que muestra <i>ip -br link</i>. La ruta "
            "172.16.0.0/21 en lugar de la ruta por defecto conserva el internet por Wi-Fi. Para cambiar de VLAN: "
            "<i>sudo nmcli con delete G4</i> y aplicar la otra fila. En Ubuntu, los nombres .local se resuelven por "
            "mDNS: <i>nslookup www.industria.local</i> sí funciona, y para el navegador o curl conviene la laptop "
            "con <i>g4.py pc</i> o un PC Windows."),
          code("\n\n".join(
              f"# {r['host']} · {r['port']} · VLAN {r['vlan']} · {r['ip']}/{r['net'].prefixlen} gw {r['gw']}\n"
              f"WIN> netsh interface ip set address \"Ethernet\" static {r['ip']} {r['net'].netmask} {r['gw']}\n"
              f"WIN> netsh interface ip set dns \"Ethernet\" static {g4.DNS_IP}\n"
              f"LNX$ sudo nmcli con add type ethernet ifname eth0 con-name G4 ipv4.method manual \\\n"
              f"       ipv4.addresses {r['ip']}/{r['net'].prefixlen} ipv4.dns {g4.DNS_IP} "
              f"ipv4.never-default yes \\\n"
              f"       ipv4.routes \"{g4.BLOCK} {r['gw']}\" && sudo nmcli con up G4"
              for r in g4.pc_table())),
          P("<b>Pruebas (iguales en ambos):</b> <i>ping &lt;gateway&gt;</i> · <i>ping &lt;IP de otra red&gt;</i> · "
            "<i>nslookup www.industria.local</i> · <i>tracert</i> (Windows) o <i>traceroute -n</i> (Linux) · "
            "navegador en <i>http://www.industria.local</i> · <i>ipconfig /all</i> o <i>ip -br addr</i> para "
            "mostrar la configuración."),
          Paragraph("Qué hacer si piden un ping", H2),
          P("1. Mover el cable al puerto de la VLAN de origen y configurar el PC con su fila.<br/>"
            "2. <b>ping al propio gateway</b>: prueba la VLAN, el trunk y la subinterfaz.<br/>"
            "3. <b>ping al gateway de la VLAN destino</b>: prueba la ruta estática y la red R5.<br/>"
            "4. <b>ping a un host de la VLAN destino</b>: prueba la ruta de retorno; ese host debe estar conectado, "
            "por ejemplo el segundo PC.<br/>"
            "Si falla el paso 2, revisar <i>show vlan brief</i> y <i>show interfaces trunk</i>. Si falla el 3 o el 4, "
            "revisar <i>show ip route</i> en los dos routers involucrados."),
          P("<b>DNS y HTTP:</b> para probarlos, los servidores tienen que estar conectados en su puerto: HTTP en "
            "SW0-1 Gi1/0/1 y DNS en SW2-3 Fa0/1. Con dos PCs, uno hace de servidor (por ejemplo, la laptop con "
            "<i>sudo python3 g4.py pc dns</i>, que arranca el DNS) y el otro hace el nslookup o abre la página. Si "
            "solo se prueba el DNS, el HTTP puede faltar: nslookup igual responde 172.16.4.130."),
          PageBreak()]

    # ---------- 11. estado para el equipo ----------
    ev_ok = bool(glob.glob("evidencias/*.txt"))
    s += [Paragraph("12. Estado del trabajo y pendientes del equipo", H1),
          tbl([["Componente", "Estado", "Cómo se verificó"],
               ["Plan VLSM y Excel con fórmulas", "Listo",
                "Excel recalculado en LibreOffice; coincide con el cálculo del script; sin solapamientos"],
               ["Configuraciones IOS (Anexo A)", "Listo", "Generadas desde el mismo plan; 6 rutas por router"],
               ["Diagrama lógico", "Listo", "Generado desde el plan (sección 1)"],
               ["Configuración de los 7 equipos", "Hecha y guardada (30/10)",
                "Por consola (boot) y por telnet (push), con write memory. Las líneas clave de cada configuración "
                "están en la running-config real de cada equipo (Anexo B)"],
               ["Conectividad", "Verificada (30/10)",
                "7 equipos y 8 gateways responden desde la laptop; cada router alcanza los 6 gateways remotos al 100 %; "
                "trunks Gi1/0/24, Gi1/0/48, Fa0/12 y Fa0/24 activos"],
               ["Perfiles de PC y servidores", "Listo",
                "10 perfiles nmcli en la laptop; modo pc (netns) probado: DNS resuelve "
                f"www.industria.local → {g4.HTTP_IP} y el HTTP responde"],
               ["Servidor DNS/HTTP en Windows", "Listo para probar",
                "windows_servidor/: FIREWALL_ABRIR.bat + 1_SERVIDOR_DNS.bat (SW2-3 Fa0/1). Lógica DNS probada con "
                "dig y nslookup (versión Python)"],
               ["Pruebas con PCs, DNS y HTTP", "Pendiente",
                "Con panel_g4.py: cada perfil queda registrado en evidencias/panel_registro.txt"],
               ["Herramientas de prueba", "Instaladas", "nslookup, dig y traceroute en la laptop"],
               ["Evidencias", "Hecha" if ev_ok else "Pendiente",
                "Anexo B: show y ping de cada equipo, última verificación y registro del panel"]],
              [4.2 * cm, 3.4 * cm, 8.8 * cm]),
          Paragraph("Checklist para el día del laboratorio", H2),
          P("☐ Si los equipos traen configuración vieja: <i>write erase</i> + <i>reload</i> "
            "(en el switch, también <i>delete flash:vlan.dat</i>).<br/>"
            f"☐ Cablear según Conexiones_G4.pdf: {g4.TRUNK_S} de Router0/1 a SW0-1 Gi1/0/24 y Gi1/0/48, de "
            f"Router2/3 a SW2-3 Fa0/12 y Fa0/24; {g4.TRANSIT_S} de los 4 routers a SW-G4 Fa0/21–24; laptop a "
            "SW-G4 Fa0/20.<br/>"
            "☐ <i>python3 g4.py boot</i>: cable de consola a cada equipo cuando lo pida, primero el switch.<br/>"
            "☐ <i>sudo python3 g4.py hosts up</i> y luego <i>python3 g4.py push</i>.<br/>"
            "☐ Pruebas de la sección 9, con capturas de nslookup, curl y traceroute.<br/>"
            "☐ <i>python3 informe.py</i> para anexar las evidencias; completar la portada.<br/>"
            "☐ Ensayar las modificaciones de la sección 10."),
          Paragraph("Archivos del proyecto", H2),
          tbl([["Archivo", "Para qué sirve", "Entregable"],
               ["VLSM_G4.xlsx", "Cálculo VLSM con fórmulas + hoja de puertos", "A"],
               ["configs/*.txt", "Configuración IOS por dispositivo (boot + completa)", "B"],
               ["diagrama_logico.pdf / .svg", "Diagrama lógico con VLAN, gateways y conexiones", "C"],
               ["evidencias/*.txt", "Salidas de show y ping que genera push", "D"],
               ["g4.py", "Plan, consola (boot), gestión (hosts), configuración por red (push), PC de prueba (pc, perfiles)", "—"],
               ["Conexiones_G4.pdf · Comandos_G4.pdf", "Cableado por máquina · comandos de referencia", "—"],
               ["informe.py, diagrama.py, vlsm_excel.py", "Generan este informe, el diagrama y el Excel", "—"],
               ["LEEME.md", "Guía rápida de cableado y comandos", "—"]],
              [5.2 * cm, 9.2 * cm, 2 * cm]),
          PageBreak()]

    # ---------- anexos ----------
    s.append(Paragraph("Anexo A. Configuraciones IOS por dispositivo", H1))
    for name, ip, _, full in g4.DEVICES:
        s += [Paragraph(f"{name} (gestión {ip})", H2), code("\n".join(full()) + "\nend\nwrite memory")]
    ev = [f"evidencias/{n}.txt" for n, *_ in g4.DEVICES if os.path.exists(f"evidencias/{n}.txt")]
    ev += sorted(glob.glob("evidencias/verificacion_*.txt"))[-1:]          # solo la verificación más reciente
    ev += [f for f in ["evidencias/panel_registro.txt"] if os.path.exists(f)]
    s += [PageBreak(), Paragraph("Anexo B. Evidencias de verificación", H1)]
    if ev:
        for f in ev:
            s += [Paragraph(os.path.basename(f), H2), code(open(f, errors="ignore").read().replace("\r", ""))]
    else:
        s.append(P("<i>Pendiente:</i> al ejecutar <i>python3 g4.py push</i> se generan las salidas en "
                   "<i>evidencias/</i>. Al volver a correr <i>python3 informe.py</i> se agregan aquí. Las capturas de "
                   "nslookup y curl se agregan con las pruebas de la sección 9."))
    SimpleDocTemplate(out, pagesize=letter, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.8 * cm,
                      bottomMargin=1.8 * cm, title="Examen G4 · Red industrial e IoT").build(
        s, onFirstPage=lambda c, d: None, onLaterPages=footer)
    print(out)


if __name__ == "__main__":
    build()
