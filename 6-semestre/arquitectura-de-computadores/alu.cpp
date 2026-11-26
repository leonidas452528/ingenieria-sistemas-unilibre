// ALU de 4 bits equivalente al circuito armado en protoboard
// (74HC283 sumador + 74HC86 XOR + 74HC08 AND).
//
// S0 = 0 -> B pasa sin invertir y Cin=0  => resultado = A + B
// S0 = 1 -> B se invierte (XOR) y Cin=1  => resultado = A - B (complemento a 2)
// El AND siempre es A AND B, sin importar S0 (igual que en el hardware).
//
// Rango cubierto: A y B de 0000 (0) a 1111 (15). Si la suma pasa de 1111,
// el bit extra se separa como "desborda" (igual que el LED rojo separado
// de los 4 verdes).
//
// Compilar (con MinGW-w64 instalado):  g++ -o alu_cpp.exe alu.cpp
// Ejecutar:                            .\alu_cpp.exe

#include <bitset>
#include <iomanip>
#include <iostream>

struct ALUResult {
    int resultado;   // Y3..Y0 -> LEDs verdes (4 bits)
    int desborda;    // Cout   -> LED rojo (1 = se paso de 1111)
    int and_result;  // 1Y..4Y -> LEDs azules
};

ALUResult alu4bit(int a, int b, int s0) {
    a &= 0xF;
    b &= 0xF;
    s0 &= 1;

    int b_xor = b ^ (s0 ? 0xF : 0x0);   // lo que hacen las 4 compuertas XOR (74HC86)
    int total = a + b_xor + s0;         // lo que hace el sumador (74HC283), Cin = S0

    ALUResult r;
    r.resultado  = total & 0xF;
    r.desborda   = (total >> 4) & 1;
    r.and_result = a & b;               // 74HC08, no depende de S0
    return r;
}

void mostrar(int a, int b, int s0) {
    ALUResult r = alu4bit(a, b, s0);
    std::cout << "A=" << std::bitset<4>(a) << " B=" << std::bitset<4>(b)
              << " S0=" << s0 << (s0 ? " (A - B)" : " (A + B)") << "\n";
    std::cout << "  Verdes (suma 4 bits) = " << std::bitset<4>(r.resultado) << "\n";
    std::cout << "  Rojo (desborda 4 bits) = " << r.desborda
               << (r.desborda ? "  (SI, se paso de 1111)" : "  (NO, cabe en 4 bits)") << "\n";
    std::cout << "  Azules (AND) = " << std::bitset<4>(r.and_result) << "\n";
    if (s0 == 0)
        std::cout << "  => " << a << " + " << b << " = " << (a + b) << "\n\n";
    else
        std::cout << "  => " << a << " - " << b << " = " << (a - b) << "\n\n";
}

int main() {
    // Caso exacto del circuito: 15 + 2 = 17
    mostrar(15, 2, 0);

    // Tabla completa: A y B recorriendo TODO el rango de 4 bits, de
    // 0000(0) a 1111(15), con S0=0 (suma). 256 combinaciones.
    std::cout << "Tabla completa: A y B de 0000(0) a 1111(15), S0=0 (suma)\n";
    std::cout << std::left << std::setw(4) << "A" << std::setw(4) << "B"
              << std::setw(7) << "suma" << std::setw(9) << "verdes"
              << std::setw(10) << "desborda" << "azules" << "\n";
    for (int a = 0; a <= 15; ++a) {
        for (int b = 0; b <= 15; ++b) {
            ALUResult r = alu4bit(a, b, 0);
            std::cout << std::left << std::setw(4) << a << std::setw(4) << b
                      << std::setw(7) << (a + b)
                      << std::setw(9) << std::bitset<4>(r.resultado)
                      << std::setw(10) << r.desborda
                      << std::bitset<4>(r.and_result) << "\n";
        }
    }
    return 0;
}
