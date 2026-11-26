#!/usr/bin/env python3
"""PDF de referencia con todos los comandos del proyecto.  python3 comandos.py"""
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import cm
from reportlab.platypus import KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer
import g4
from informe import H1, H2, P, code, footer, tbl

W = [6.6 * cm, 9.8 * cm]


def t(rows):
    return tbl([["Comando", "Qué hace"]] + rows, W)


def build(out="Comandos_G4.pdf"):
    rt = g4.RT_IP
    devs = [["SW-G4 (3560) · Central", str(g4.SW_IP)]] + [[f"Router{i}", str(rt[i])] for i in range(4)] + \
           [[f"{g4.ACC[a][0]} ({('2960-S', '2960 24TT')[a]}) · Switch{min(g4.ACC[a][3])} + Switch{max(g4.ACC[a][3])}",
             str(g4.acc_ip(a)[0])] for a in range(2)]
    s = [Paragraph("Examen G4 · Comandos de referencia", H1),
         P("Todos los equipos: usuario <b>cisco</b>, contraseña <b>cisco</b>, también para <i>enable</i>. "
           f"Interfaces de los routers: {g4.TRUNK_S} = trunk 802.1Q, {g4.TRANSIT_S} = tránsito R5."),

         Paragraph("1. Cambiar de un equipo a otro (sin cable de consola)", H2),
         tbl([["Equipo", "IP de gestión (telnet)"]] + devs, [5 * cm, 11.4 * cm]),
         Spacer(1, 4),
         P("Los routers también responden en cualquiera de sus gateways (por ejemplo, Router1 en 172.16.3.1), así que "
           "desde un PC en cualquier VLAN se llega a todos. Los tres switches tienen <i>ip default-gateway</i>, así que "
           "también se alcanzan desde cualquier VLAN: SW-G4 en la red de tránsito, SW0-1 en la VLAN 340 y SW2-3 en "
           "la VLAN 380."),
         t([["telnet 172.16.5.34", "Desde la laptop, el Windows o un router: abre una sesión en Router1"],
            ["exit", "Cierra la sesión y vuelve al equipo anterior"],
            ["Ctrl+Shift+6 y luego x", "Deja la sesión abierta en segundo plano y vuelve al equipo de origen"],
            ["show sessions", "Lista las sesiones abiertas desde este equipo"],
            ["resume 1", "Vuelve a la sesión 1 (o solo ENTER para la última)"],
            ["disconnect 1", "Cierra la sesión 1"],
            ["show users", "Muestra quién está conectado (consola o vty)"]]),
         P("<b>Desde Windows:</b> activar el cliente telnet una vez (como administrador: <i>dism /online "
           "/Enable-Feature /FeatureName:TelnetClient</i>) o usar PuTTY (tipo Telnet, puerto 23). "
           "<b>Desde la laptop:</b> <i>telnet 172.16.5.33</i>. Por gestión directa: cable en Fa0/20 y "
           "<i>sudo python3 g4.py hosts up</i>, o cable en un puerto access con su perfil <i>nmcli con up PC-Rx</i>."),

         Paragraph("2. Modos y guardado en Cisco IOS", H2),
         t([["enable", "Modo privilegiado (#)"],
            ["configure terminal", "Modo de configuración global, (config)#"],
            ["interface FastEthernet0/0.310", "Entra a una interfaz o subinterfaz"],
            ["exit / end", "Sube un nivel / vuelve a # desde cualquier modo"],
            ["write memory", "Guarda la running-config en la startup-config (igual a copy running-config startup-config)"],
            ["do show ...", "Ejecuta un show sin salir del modo configuración"],
            ["terminal length 0", "Muestra la salida sin pausas --More--"],
            ["terminal monitor", "Muestra los mensajes de log en una sesión telnet"]]),
         PageBreak(),

         Paragraph("3. Verificación (lo que pide el examen)", H2),
         t([["show vlan brief", "SW0-1: VLAN 310–340 · SW2-3: VLAN 350–380 · SW-G4: VLAN 300"],
            ["show interfaces trunk", "SW0-1: Gi1/0/24 y Gi1/0/48 · SW2-3: Fa0/12 y Fa0/24 (hacia sus routers) · SW-G4: Fa0/20 (laptop)"],
            ["show interfaces status", "Switch: estado y VLAN de cada puerto"],
            ["show ip interface brief", "Router: subinterfaces y tránsito up/up con su IP"],
            ["show ip route", "Router: C/L para las 2 LAN y R5, y 6 rutas S"],
            ["show ip route static", "Solo las rutas estáticas"],
            ["show running-config / show startup-config", "Configuración actual / guardada"],
            ["ping 172.16.2.1", "Prueba de alcance (en IOS: ! = respuesta, . = sin respuesta)"],
            ["traceroute 172.16.5.10", "Camino salto por salto"],
            ["show cdp neighbors", "Qué equipo Cisco está conectado en cada puerto (útil para revisar el cableado)"]]),

         Paragraph("4. Modificaciones de la sustentación", H2),
         code("! Cambiar un puerto de VLAN (PC-R8 de la VLAN 370 a la 380) y restaurar\nSW2-3# configure terminal\n"
              "SW2-3(config)# interface FastEthernet0/13\nSW2-3(config-if)# switchport access vlan 380\n"
              "SW2-3(config-if)# end\nSW2-3# show vlan brief\n"
              "SW2-3(config-if)# switchport access vlan 370      ! restaurar\n\n"
              "! Corregir una ruta estática\nRouter0(config)# no ip route 172.16.2.0 255.255.255.0 172.16.5.36\n"
              "Router0(config)# ip route 172.16.2.0 255.255.255.0 172.16.5.35\nRouter0# write memory\n\n"
              "! Apagar y prender una interfaz\nRouter2(config)# interface FastEthernet0/1\n"
              "Router2(config-if)# shutdown\nRouter2(config-if)# no shutdown\n\n"
              "! Cambiar las VLAN permitidas en un trunk\n"
              "SW0-1(config)# interface GigabitEthernet1/0/24\nSW0-1(config-if)# switchport trunk allowed vlan 310,320"),

         Paragraph("5. PCs de prueba", H2),
         tbl([["Windows (CMD como administrador)", "Linux (laptop)"],
              ['netsh interface ip set address "Ethernet" static IP MÁSCARA GW', "nmcli con up PC-R3   (perfil ya creado)"],
              ['netsh interface ip set dns "Ethernet" static 172.16.4.2', "sudo python3 g4.py pc r3   (terminal PC-R3#)"],
              ['netsh interface ip set address "Ethernet" dhcp', "nmcli con down PC-R3"],
              ["ipconfig /all", "ip -br addr · resolvectl status"],
              ["ping · tracert · nslookup www.industria.local", "ping · traceroute -n · nslookup www.industria.local"],
              ["navegador: http://www.industria.local", "curl http://www.industria.local"]],
             [8.2 * cm, 8.2 * cm]),
         P("La tabla de IP por puerto está en Conexiones_G4.pdf (sección 2) y en <i>python3 g4.py tabla</i>."),
         PageBreak(),

         Paragraph("6. Scripts de la laptop (~/redes_g4)", H2),
         t([["python3 g4.py plan", "Genera configs/, el Excel VLSM y el diagrama"],
            ["python3 g4.py boot [/dev/ttyUSB0]", "Una pasada por consola: configura completo cada equipo"],
            ["sudo python3 g4.py hosts up | down", "Laptop en SW-G4 Fa0/20: gestión 172.16.5.38 y ruta a todas las redes"],
            ["python3 g4.py push [Router2]", "Por telnet: reaplica, guarda y deja evidencias/"],
            ["sudo python3 g4.py pc r3", "La laptop se vuelve PC-R3 en un puerto access"],
            ["python3 g4.py perfiles [borrar]", "Crea o borra los perfiles nmcli PC-R1…PC-R9, SRV-HTTP, SRV-DNS"],
            ["python3 g4.py tabla", "Tabla de puerto, IP, máscara, gateway y DNS"],
            ["python3 informe.py · conexiones.py · comandos.py", "Regeneran los tres PDF"],
            ["minicom -D /dev/ttyUSB0 -b 9600", "Consola manual (routers, 3560 y 2960 24TT); 2960-S: /dev/ttyACM0 (USB)"]]),

         Paragraph("7. Limpieza y recuperación (lo que hicimos con los equipos)", H2),
         t([["delete flash:vlan.dat", "Borra las VLAN (switch)"],
            ["write erase", "Borra la startup-config"],
            ["reload", "Reinicia (responder no a «Save?»)"],
            ["ROMMON: confreg 0x2142", "Router: arranca ignorando la configuración (se entra a ROMMON sin la CF o con Break)"],
            ["config-register 0x2102", "Router: vuelve al arranque normal (obligatorio después)"],
            ["Botón MODE al prender (15 s)", "Switch: entra al boot loader switch: (recuperación de contraseña)"],
            ["switch: flash_init · dir flash:", "Inicializa y lista la flash en el boot loader"],
            ["switch: delete flash:config.text", "Borra la configuración (también private-config.text, vlan.dat)"],
            ["switch: boot flash:ruta/imagen.bin", "Arranca un IOS específico"],
            ["switch: fsck flash: · format flash:", "Revisa o formatea la flash"],
            ["switch: set BAUD 9600", "Velocidad de la consola del boot loader"],
            ["copy flash:imagen.bin tftp://IP/archivo", "Respalda el IOS por TFTP (sudo python3 tftp_rx.py ios)"],
            ["switch: copy xmodem: flash:archivo.bin", "Recibe un IOS por consola (python3 revivir_3560.py)"]]),
         P("<b>Al arrancar sin configuración:</b> «initial configuration dialog?» → <b>no</b>; «terminate "
           "autoinstall?» → <b>yes</b>. En el boot loader no se usa la tecla de borrar: si te equivocas, ENTER y "
           "escribe de nuevo.")]
    SimpleDocTemplate(out, pagesize=letter, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.8 * cm,
                      bottomMargin=1.8 * cm, title="Comandos G4").build(s, onFirstPage=footer, onLaterPages=footer)
    print(out)


if __name__ == "__main__":
    build()
