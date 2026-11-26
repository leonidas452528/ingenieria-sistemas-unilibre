"""
ALU de 4 bits equivalente al circuito armado en protoboard
(74HC283 sumador + 74HC86 XOR + 74HC08 AND).

- S0 = 0 -> el bus B pasa sin invertir y Cin=0  => resultado = A + B
- S0 = 1 -> el bus B se invierte (XOR) y Cin=1  => resultado = A - B (complemento a 2)
- El AND siempre es A AND B, sin importar S0 (igual que en el hardware).

Rango cubierto: A y B se manejan como 4 bits, es decir de 0000 (0) a 1111 (15).
Si el resultado de la suma pasa de 1111 (15), el bit extra (desborde/carry)
se separa del resultado de 4 bits, tal como el LED rojo separado de los verdes.
"""


def alu_4bit(a: int, b: int, s0: int) -> dict:
    a &= 0xF
    b &= 0xF
    s0 &= 1

    b_xor = b ^ (0xF if s0 else 0x0)   # esto hacen las 4 compuertas XOR (74HC86)
    total = a + b_xor + s0             # esto hace el sumador (74HC283), Cin = S0

    return {
        "resultado": total & 0xF,        # Y3..Y0 -> LEDs verdes (4 bits, 0000-1111)
        "desborda": (total >> 4) & 1,    # Cout   -> LED rojo (1 = se paso de 1111)
        "and": a & b,                    # 1Y..4Y -> LEDs azules (74HC08)
    }


def mostrar(a: int, b: int, s0: int) -> None:
    r = alu_4bit(a, b, s0)
    op = "A - B" if s0 else "A + B"
    print(f"A={a:04b} B={b:04b} S0={s0} ({op})")
    print(f"  Verdes (suma 4 bits) = {r['resultado']:04b}")
    print(f"  Rojo   (desborda 4 bits) = {r['desborda']}  "
          f"({'SI, se paso de 1111' if r['desborda'] else 'NO, cabe en 4 bits'})")
    print(f"  Azules (AND)  = {r['and']:04b}")
    if s0 == 0:
        print(f"  => {a} + {b} = {a + b}  (valor real de 5 bits, no solo los 4 verdes)")
    else:
        print(f"  => {a} - {b} = {a - b}")
    print()


if __name__ == "__main__":
    # Caso exacto del circuito: 15 + 2 = 17
    mostrar(15, 2, 0)

    # Tabla completa: A y B recorriendo TODO el rango de 4 bits,
    # de 0000 (0) hasta 1111 (15), con S0=0 (suma). 256 combinaciones.
    print("Tabla completa: A y B de 0000(0) a 1111(15), S0=0 (suma)")
    print(f"{'A':>2} {'B':>2} {'suma':>5}  {'verdes':>6} {'desborda':>9} {'azules':>7}")
    for a in range(16):
        for b in range(16):
            r = alu_4bit(a, b, 0)
            print(
                f"{a:2d} {b:2d} {a + b:5d}  {r['resultado']:04b}"
                f"{r['desborda']:10d}   {r['and']:04b}"
            )
