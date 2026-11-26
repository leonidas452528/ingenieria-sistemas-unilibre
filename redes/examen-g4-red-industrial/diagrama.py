"""Diagrama lógico (SVG) generado desde el plan de g4.py. Lo llama g4.py plan."""
from html import escape

W, H = 1600, 960


def box(x, y, w, h, lines, fill, bold=True):
    t = [f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="#334" />']
    y0 = y - h / 2 + 18
    for i, s in enumerate(lines):
        wgt = "bold" if i == 0 and bold else "normal"
        t.append(f'<text x="{x}" y="{y0 + i * 15}" text-anchor="middle" font-weight="{wgt}">{escape(s)}</text>')
    return t


def line(a, b, label="", dash=False):
    (x1, y1), (x2, y2) = a, b
    d = ' stroke-dasharray="6,4"' if dash else ""
    t = [f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#556" stroke-width="2"{d} />']
    if label:
        t.append(f'<text x="{(x1 + x2) / 2}" y="{(y1 + y2) / 2 - 6}" text-anchor="middle" '
                 f'font-size="11" fill="#a33">{escape(label)}</text>')
    return t


def short(n):
    return n.replace("GigabitEthernet", "Gi").replace("FastEthernet", "Fa")


def build(plan, ports, rt_ip, sw_ip, laptop_ip, http_ip, dns_ip, trunk_if, transit_if, path, model="2811"):
    by_vlan = {}
    for p, (vs, use, v) in ports.items():
        for vl in (v if isinstance(v, list) else [v]):
            by_vlan.setdefault(vl, []).append((p, vs, use, isinstance(v, list)))
    r5 = next(p for p in plan if p["name"] == "R5")
    cx, cy = W / 2, H / 2 - 30
    out = box(cx, cy, 300, 80, ["SW-G4 (Catalyst 3560) · switch Central (Cluster1)", f"R5 tránsito {r5['net']} · VLAN 300",
                                f"SVI gestión {sw_ip} · sin ip routing"], "#fde9c8")
    links, nodes = [], out
    for i in range(4):
        left, top = i in (0, 1), i in (0, 2)
        s = -1 if left else 1
        ry = 230 if top else 670
        rx, svx, vx = cx + s * 240, cx + s * 470, cx + s * 690
        tport = next(p for p, (vs, use, v) in ports.items() if use.startswith(f"TRANSITO Router{i} "))
        trk = next((p, v) for p, (vs, use, v) in ports.items() if use == f"TRUNK Router{i}")
        nodes += box(rx, ry, 150, 50, [f"Router{i} ({model})", f"{short(transit_if)} {rt_ip[i]}"], "#d6e6f5")
        sw, tp = trk[0].split(" ", 1) if " " in trk[0] else ("SW-G4", trk[0])
        nodes += box(svx, ry, 160, 66, [f"Switch{i} (en {sw})", f"trunk {tp} → {short(trunk_if)}",
                                        f"VLAN {','.join(map(str, trk[1]))}"], "#fde9c8")
        links += line((rx, ry), (cx + s * 150, cy), f"{tport} ↔ {short(transit_if)}")
        links += line((svx, ry), (rx, ry), "802.1Q")
        for k, p in enumerate(q for q in plan if q["rt"] == i):
            vy = ry + (-75 if k == 0 else 75)
            acc = [x[0].split(" ")[-1] for x in by_vlan[p["vlan"]] if not x[3]]
            extra = [f"{n} {a}" for n, a in (("HTTP", http_ip), ("DNS", dns_ip)) if a in p["net"]]
            nodes += box(vx, vy, 210, 82 + 15 * len(extra),
                         [f"{p['name']} · VLAN {p['vlan']} · {p['hosts']} hosts", str(p["net"]),
                          f"GW {p['hl'][0]} ({short(trunk_if)}.{p['vlan']})",
                          f"Acceso {', '.join(acc)}"] + extra, "#e3f1df")
            links += line((vx, vy), (svx, ry))
    lap = next((p, v) for p, (vs, use, v) in ports.items() if use.startswith("LAPTOP"))
    nodes += box(cx, cy + 190, 300, 66, ["Laptop de gestión", f"{lap[0]} trunk · {laptop_ip}/29",
                                         "telnet a los 7 equipos (cisco/cisco)"], "#eee", True)
    links += line((cx, cy + 40), (cx, cy + 157), f"{lap[0]} trunk VLAN " + ",".join(map(str, lap[1])), dash=True)
    leg = ["Rutas estáticas: cada router → 6 LAN remotas vía la IP de tránsito del router dueño (R5).",
           "Sin RIP/OSPF/EIGRP. Gateways solo en subinterfaces 802.1Q; el switch no enruta.",
           "SW-G4 (3560) = Central · SW0-1 (2960-S) = Switch0 (Gi1/0/1–24) + Switch1 (25–48) · SW2-3 (2960) = Switch2 (Fa0/1–12) + Switch3 (13–24)."]
    nodes += [f'<text x="40" y="{H - 70 + 16 * j}" font-size="13">{escape(s)}</text>' for j, s in enumerate(leg)]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'font-family="DejaVu Sans, Arial" font-size="12">'
           f'<rect width="100%" height="100%" fill="#fff"/>'
           f'<text x="{W / 2}" y="34" text-anchor="middle" font-size="20" font-weight="bold">'
           f'Examen G4 · Red industrial e IoT · Diagrama lógico (172.16.0.0/21)</text>'
           + "".join(links + nodes) + "</svg>")
    with open(path, "w") as f:
        f.write(svg)
