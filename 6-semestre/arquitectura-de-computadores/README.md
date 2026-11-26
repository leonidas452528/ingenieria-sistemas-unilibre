# ALU de 4 bits en software (Python, C++ y ensamblador)

Estos tres archivos (`alu.py`, `alu.cpp`, `alu.asm`) hacen exactamente lo mismo
que el circuito armado en la protoboard con el 74HC283 (sumador), el 74HC86
(XOR) y el 74HC08 (AND). La idea es mostrar que lo que hacían los chips con
cables se puede escribir como código, en distintos niveles de abstracción:
Python (alto nivel), C++ (nivel medio) y ensamblador (el más cercano al
hardware real).

## 1. La lógica que comparten los tres archivos

Todo se reduce a estas cuatro operaciones, que son literalmente la traducción
de las conexiones que hiciste en la protoboard:

1. **`b_xor = B XOR (S0 ? 1111 : 0000)`** — esto hacen las 4 compuertas del
   74HC86. Si `S0=0`, B pasa sin cambios. Si `S0=1`, B se invierte bit a bit
   (complemento a 1).
2. **`total = A + b_xor + S0`** — esto hace el 74HC283. El `S0` entra como
   `Cin` (acarreo inicial), igual que en tu cableado del bloque 3.
3. **`verdes = total & 1111`** — los 4 bits bajos del resultado (lo que
   encienden los LEDs verdes).
4. **`desborda = bit 5 de total`** — si el resultado no cupo en 4 bits, este
   bit se enciende (el LED rojo). Por eso el rango que maneja el circuito es
   de `0000` (0) a `1111` (15): con 4 bits normales solo puedes representar
   esos 16 valores, y todo lo que se pase de ahí se ve reflejado únicamente en
   este bit extra.
5. **`azules = A AND B`** — siempre, sin importar `S0` (el 74HC08 no está
   conectado al control S0, solo a los buses A y B directos).

Cuando `S0=1`, el paso 1 y el `+1` del paso 2 arman el complemento a 2 de B,
así que `total = A - B` matemáticamente. Es la misma razón por la que el
bloque de XOR + Cin compartido te sirve para sumar y restar con el mismo chip.

## 2. Qué hace cada archivo

- **`alu.py`**: define `alu_4bit(a, b, s0)`, que regresa un diccionario con
  `resultado`, `desborda` y `and`. `mostrar()` imprime un caso puntual, y el
  bloque principal corre el caso 15+2=17 y después una tabla completa con
  A=1111 fijo y B recorriendo los 16 valores posibles (0000 a 1111), mostrando
  en cada fila si hubo desborde.
- **`alu.cpp`**: la misma lógica, con una función `alu4bit` que regresa un
  `struct ALUResult`. Usa `std::bitset<4>` para imprimir en binario, igual
  que el `:04b` de Python.
- **`alu.asm`**: la misma lógica pero escrita directamente en instrucciones
  de CPU (x86-64), pensado para compilar en Windows con MinGW-w64 (no
  necesita WSL).

## 3. Cómo instalar el compilador (sin WSL)

1. Instala **MSYS2** (https://www.msys2.org/), el instalador de Windows normal.
2. Abre el acceso directo **"MSYS2 MinGW64"** (no el genérico "MSYS2") desde
   el menú inicio, y corre una sola vez:
   ```
   pacman -Syu
   ```
   (puede pedirte cerrar y reabrir la ventana; si lo hace, vuelve a abrir
   "MSYS2 MinGW64" y sigue).
3. Instala el compilador y el ensamblador:
   ```
   pacman -S mingw-w64-x86_64-gcc mingw-w64-x86_64-nasm
   ```
4. Agrega `C:\msys64\mingw64\bin` a la variable de entorno PATH de Windows
   (Panel de control → Sistema → Configuración avanzada → Variables de
   entorno → Path → Nueva).
5. Instala **Python** desde python.org (marca la casilla "Add to PATH" durante
   la instalación).
6. Abre la carpeta con estos archivos en VS Code y usa la terminal integrada
   normal (PowerShell), ya no necesitas WSL ni nada especial.

## 4. Cómo compilar y correr cada uno

Desde la terminal de VS Code, parado en la carpeta de los archivos:

```
python alu.py
```

```
g++ -o alu_cpp.exe alu.cpp
.\alu_cpp.exe
```

```
nasm -f win64 alu.asm -o alu.obj
gcc alu.obj -o alu_asm.exe
.\alu_asm.exe
```

Los tres deben imprimir el mismo resultado para 15+2=17 y la misma tabla de
0000 a 1111.

## 5. Cómo explicar el código (guía para tu sustentación)

**Para el C++:** explica que `alu4bit` es una función que recibe A, B y S0
(los mismos "buses" del circuito) y hace, en orden, exactamente las mismas 5
operaciones de la sección 1. Señala en el código dónde está cada compuerta:
la línea de `b_xor` son las 4 XOR, la línea de `total` es el sumador, el
`& 0xF` separa los verdes, el `>> 4 & 1` es el rojo, y `a & b` es el AND
independiente. El `struct ALUResult` es solo una forma de agrupar "lo que
sale de los tres chips" en un solo paquete de datos, como si fuera el bus de
salida.

**Para el ensamblador:** la idea clave que hay que transmitir es que aquí no
hay "funciones" con nombres bonitos ni operadores `+`/`&` — todo son
instrucciones que mueven bits entre registros del procesador, que son el
equivalente a los pines de un chip pero dentro de la CPU. Puntos para
explicar:
- Los registros `r12, r13, r14` guardan A, B y S0 (como si fueran las líneas
  de los DIP switches conectadas a un chip).
- `neg` + `and rax,0xF` construyen la máscara `0000`/`1111` para el XOR —
  es la manera en que la CPU decide, en una sola instrucción, si va a invertir
  B o no, dependiendo de S0.
- `xor rax, r13` es literalmente la compuerta XOR aplicada a los 4 bits de B.
- Los dos `add` seguidos arman `A + b_xor + S0`, igual que el sumador físico
  con su Cin.
- `and r15, 0xF` recorta el resultado a 4 bits (los verdes); `shr rbx,4` /
  `and rbx,1` extraen justo el quinto bit (el rojo/desborde).
- `and rax, r13` al final es el AND de los LEDs azules, hecho aparte del resto.
- La parte de `printf` (registros `rcx, rdx, r8, r9`) no es lógica del ALU:
  es solo el mecanismo que usa Windows para pasarle argumentos a una función
  externa (aquí, para poder imprimir el resultado en pantalla). Vale la pena
  aclarar esto para que no se confunda con la lógica del ALU en sí.

En resumen: la parte que realmente "es" el ALU es siempre la misma (las 6-7
instrucciones dentro de `alu4bit`); todo lo demás (`main`, los `printf`) es
solo para poder ver el resultado, igual que los LEDs son solo la forma de ver
el resultado del circuito físico.
