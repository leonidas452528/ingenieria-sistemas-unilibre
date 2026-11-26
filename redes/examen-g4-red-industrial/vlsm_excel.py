"""Excel VLSM con fórmulas (no valores pegados). Lo llama g4.py plan."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

AREA = {"R1": "Supervisión", "R2": "Sensores IoT", "R3": "Controladores PLC", "R4": "Mantenimiento",
        "R5": "Tránsito entre routers", "R6": "Servidores y servicios", "R7": "Producción",
        "R8": "Logística", "R9": "Administración"}
HEAD = ["Red", "Área", "VLAN", "Hosts mín.", "Bits host (n)", "2^n", "2^n−2", "Prefijo",
        "Máscara bin. último octeto", "Máscara decimal", "Offset en bloque", "Dirección de red",
        "Primer host", "Último host", "Broadcast", "Gateway", "Servidor reservado", "Asignación física"]


def ip(x):  # base 172.16.0.0; el offset cabe en los dos últimos octetos
    return f'"172.16."&INT(({x})/256)&"."&MOD(({x}),256)'


def build(plan, ports, path, trunk_s="Fa0/0", mgmt=None):
    wb = Workbook()
    ws = wb.active
    ws.title = "VLSM"
    ws.append(["Bloque elegido: 172.16.0.0/21 (privado RFC 1918, histórica clase B). Filas de mayor a menor."])
    ws.append(HEAD)
    for c in ws[2]:
        c.font, c.fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="1F4E78")
    trunk = {v[2][0]: p for p, v in ports.items() if isinstance(v[2], list) and v[1].startswith("TRUNK Router")}
    for k, p in enumerate(plan):
        r = k + 3
        rt = p["rt"]
        if p["name"] == "R5":
            phys, gw, srv = "puerto 0/1 de Router0..3 → SW-G4 Fa0/21-24 (VLAN 300); .37 SW, .38 laptop", \
                "n/a — routers: +1..+4", "—"
        else:
            acc = [q for q, v in ports.items() if v[2] == p["vlan"]]
            first_vlan = [q["vlan"] for q in plan if q["rt"] == rt and q["vlan"]]
            tr = trunk.get(min(first_vlan))
            phys = f"Router{rt} {trunk_s}.{p['vlan']} · trunk {tr} · acceso {', '.join(acc)}"
            gw = f"=M{r}"
            role = {"R1": "HTTP", "R6": "DNS"}.get(p["name"])
            sw, off = (mgmt or {}).get(p["name"], (None, 0))
            srv = f'="{role} "&{ip(f"K{r}+2")}' if role else \
                f'="Gestión {sw} "&{ip(f"K{r}+{off}")}' if sw else "—"
        ws.append([p["name"], AREA[p["name"]], p["vlan"] or "sin VLAN de usuario", p["hosts"],
                   f"=ROUNDUP(LOG(D{r}+2,2),0)", f"=2^E{r}", f"=F{r}-2", f'="/"&(32-E{r})',
                   f"=DEC2BIN(IF(E{r}>=8,0,256-2^E{r}),8)",
                   f'=IF(E{r}>=8,"255.255."&(256-2^(E{r}-8))&".0","255.255.255."&(256-2^E{r}))',
                   0 if k == 0 else f"=K{r - 1}+F{r - 1}",
                   f"={ip(f'K{r}')}", f"={ip(f'K{r}+1')}", f"={ip(f'K{r}+F{r}-2')}", f"={ip(f'K{r}+F{r}-1')}",
                   gw, srv, phys])
    last = len(plan) + 2
    rows = [("Total direcciones asignadas", f"=SUM(F3:F{last})"),
            ("Bits del bloque contenedor", f"=ROUNDUP(LOG(B{last + 2},2),0)"),
            ("Bloque contenedor mínimo", f'="172.16.0.0/"&(32-B{last + 3})'),
            ("Capacidad del bloque", f"=2^B{last + 3}"),
            ("Uso del bloque", f"=B{last + 2}/B{last + 5}"),
            ("Libre para crecimiento", f"=B{last + 5}-B{last + 2}")]
    ws.append([])
    for t, f in rows:
        ws.append([t, f])
        ws.cell(ws.max_row, 1).font = Font(bold=True)
    ws.cell(last + 6, 2).number_format = "0.0%"
    for col, w in zip("ABCDEFGHIJKLMNOPQR", [6, 22, 10, 9, 9, 7, 8, 8, 14, 17, 9, 15, 15, 15, 15, 15, 20, 70]):
        ws.column_dimensions[col].width = w

    pt = wb.create_sheet("Puertos")
    pt.append(["Switch y puerto", "Switch del enunciado", "Conecta a", "Modo", "VLAN(s)"])
    for c in pt[1]:
        c.font = Font(bold=True)
    for q, (vs, use, v) in ports.items():
        pt.append([q, vs, use, "trunk 802.1Q" if isinstance(v, list) else "access",
                   ",".join(map(str, v)) if isinstance(v, list) else v])
    for col, w in zip("ABCDE", [20, 20, 26, 14, 10]):
        pt.column_dimensions[col].width = w
    wb.save(path)
