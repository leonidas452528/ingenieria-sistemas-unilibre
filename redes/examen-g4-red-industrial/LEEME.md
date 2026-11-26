# Examen G4 — red industrial e IoT

Guías en PDF: **Conexiones_G4.pdf** (cableado por máquina), **Comandos_G4.pdf** (referencia) e
**Informe_Examen_G4_Red_Industrial.pdf**. Usuario y contraseña en todos los equipos: `cisco` / `cisco`.

## Equipos (3 switches físicos para los 5 del enunciado)
- Router0–Router3: cuatro Cisco 2811. Fa0/0 = trunk 802.1Q, Fa0/1 = tránsito R5 (detectadas por `boot`, en interfaces.json).
- **SW-G4** (Catalyst 3560) = switch **Central** (Cluster1): Fa0/21–24 en VLAN 300 (tránsito R5), Fa0/20 = laptop.
- **SW0-1** (2960-S #1) partido a la mitad: puertos 1–24 = **Switch0**, 25–48 = **Switch1**.
- **SW2-3** (2960 de 24 puertos, WS-C2960-24TT-L) partido a la mitad: Fa0/1–12 = **Switch2**, Fa0/13–24 = **Switch3**.
- Cada switch de acceso solo se conecta a su router; los switches no se conectan entre sí.

| Router | Fa0/0 (trunk) va a | Fa0/1 (tránsito) va a | Gestión (telnet) |
|---|---|---|---|
| Router0 | SW0-1 Gi1/0/24 (VLAN 310,320) | SW-G4 Fa0/21 | 172.16.5.33 |
| Router1 | SW0-1 Gi1/0/48 (VLAN 330,340) | SW-G4 Fa0/22 | 172.16.5.34 |
| Router2 | SW2-3 Fa0/12 (VLAN 350,360) | SW-G4 Fa0/23 | 172.16.5.35 |
| Router3 | SW2-3 Fa0/24 (VLAN 370,380) | SW-G4 Fa0/24 | 172.16.5.36 |

Gestión de los switches: SW-G4 172.16.5.37 · SW0-1 172.16.4.194 · SW2-3 172.16.5.29 (todos con `ip default-gateway`).
SW0-1 tiene además SVI en las VLAN 310 (172.16.4.189), 320 (172.16.0.3) y 330 (172.16.3.2): modificación del docente
(30/10). Él había puesto la Vlan310 en 172.16.4.130, que chocaba con el servidor HTTP; se movió a .189.

| Switch | Puertos access (4 por VLAN) | Servidor |
|---|---|---|
| SW0-1 | 310: Gi1/0/1–4 · 320: 5–8 · 330: 25–28 · 340: 29–32 | HTTP en Gi1/0/1 |
| SW2-3 | 350: Fa0/1–4 · 360: 5–8 · 370: 13–16 · 380: 17–20 | DNS en Fa0/1 |

## Pasos
1. `python3 g4.py plan`: genera `configs/`, `VLSM_G4.xlsx` y el diagrama.
2. `python3 g4.py boot [/dev/ttyUSB0]`: una pasada por consola, un equipo a la vez. Cada equipo queda con su
   configuración completa y guardada. Routers, 3560 y 2960 24TT: rollover + adaptador (`/dev/ttyUSB0`); 2960-S: USB mini-B (`/dev/ttyACM0`).
3. Laptop a SW-G4 Fa0/20 y `sudo python3 g4.py hosts up` (gestión 172.16.5.38 + ruta a todas las redes por Router0).
4. `python3 g4.py push`: entra por telnet a los 7 equipos, reaplica, guarda y deja evidencias (show y ping) en `evidencias/`.
   Para uno solo: `python3 g4.py push SW0-1`.
5. `python3 informe.py && python3 conexiones.py && python3 comandos.py` regeneran los PDF.

Una sola vez en la laptop: `sudo apt install dnsutils traceroute` (para `nslookup` y `traceroute`).

## PC de pruebas moviendo el cable (sección 11 del informe)
`python3 g4.py tabla` muestra switch, puerto, hostname, IP, máscara, gateway y DNS de cada PC (IP = red + 10).
- Laptop: cable al puerto de la tabla y `nmcli con up PC-R3` (perfiles creados con `python3 g4.py perfiles`),
  o `sudo python3 g4.py pc r3`, que abre una terminal `PC-R3#` con esa configuración (`exit` la deshace).
- Windows: `netsh interface ip set address "Ethernet" static <IP> <máscara> <gateway>` y
  `netsh interface ip set dns "Ethernet" static 172.16.4.2`.

## Servidores
- HTTP 172.16.4.130/26, gateway .129, en **SW0-1 Gi1/0/1**: `sudo python3 g4.py pc http` (laptop) o en otro PC
  `sudo python3 -m http.server 80` con un `index.html` que identifique al grupo y la red.
- DNS 172.16.4.2/25, gateway .1, en **SW2-3 Fa0/1**: `sudo python3 g4.py pc dns` (laptop) o
  `sudo dnsmasq -d --no-resolv --no-hosts -z -i <eth> --address=/www.industria.local/172.16.4.130`.
- Pruebas desde cualquier PC: `nslookup www.industria.local` y `http://www.industria.local` en el navegador.

## Laptop como trunk (opcional)
`sudo python3 g4.py hosts up|down` usa la NIC cableada como trunk 802.1Q hacia SW-G4 Fa0/20: crea la gestión
(VLAN 300) y, si ese trunk llevara VLAN de usuario, un host virtual (network namespace) por VLAN. En el diseño final el
central solo lleva la VLAN 300, así que se usa para la gestión.
