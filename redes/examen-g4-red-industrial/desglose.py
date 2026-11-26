#!/usr/bin/env python3
"""Desglose completo del proyecto + banco de preguntas para la sustentación.  python3 desglose.py"""
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import cm
from reportlab.platypus import KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer
import g4
from informe import H1, H2, P, code, footer, tbl
from vlsm_excel import AREA


def qa(n, q, a):
    return KeepTogether([P(f"<b>{n}. {q}</b>"), P(a), Spacer(1, 2)])


def build(out="Desglose_y_Preguntas_G4.pdf"):
    plan, net = g4.PLAN, g4.NET
    total = sum(2 ** p["bits"] for p in plan)
    s = [Paragraph("Examen G4 · Desglose completo y preguntas de sustentación", H1),
         P("Grupo G4 · Luisa Catalina Aponte Caceres · Kevin Alejandro Diaz · Ana Sofia Muñoz · "
           "William Andres Ortiz Estrada · Redes de Computadores · Universidad Libre, Cali"),

         Paragraph("1. Resumen", H2),
         P("Se implementó en equipos Cisco reales la red industrial del enunciado: nueve redes con VLSM sobre "
           f"{g4.BLOCK}, ocho VLAN de usuario, router-on-a-stick con subinterfaces 802.1Q en cuatro routers, una red "
           "de tránsito compartida (R5) a través de un switch central, rutas estáticas sin protocolos dinámicos, y "
           "servicios DNS y HTTP. <b>Resultado verificado:</b> los 7 equipos y los 8 gateways responden con 0 % de "
           "pérdida desde la laptop de gestión, y cada router alcanza los 6 gateways remotos al 100 %. Las "
           "configuraciones quedaron guardadas en la startup-config de cada equipo."),

         Paragraph("2. Equipos y papel de cada uno", H2),
         tbl([["Equipo físico", "Papel en el enunciado", "Conexiones", "Gestión"],
              ["Catalyst 3560 V2 (SW-G4)", "Switch central (Cluster1)", "Fa0/21–24 ← Fa0/1 de Router0–3 · Fa0/20 laptop",
               str(g4.SW_IP)],
              ["Catalyst 2960-S 48 p. (SW0-1)", "Switch0 (Gi1/0/1–24) + Switch1 (25–48)",
               "Gi1/0/24 ← Router0 · Gi1/0/48 ← Router1", str(g4.acc_ip(0)[0])],
              ["Catalyst 2960-24TT (SW2-3)", "Switch2 (Fa0/1–12) + Switch3 (13–24)",
               "Fa0/12 ← Router2 · Fa0/24 ← Router3", str(g4.acc_ip(1)[0])],
              ["4 × Cisco 2811", "Router0–Router3", "Fa0/0 trunk 802.1Q · Fa0/1 tránsito R5",
               "172.16.5.33–.36"],
              ["Laptop Linux + PC Windows", "PCs de prueba y servidores", "Puerto access de la VLAN a probar", "—"]],
             [4.2 * cm, 4.2 * cm, 5.6 * cm, 2.4 * cm]),
         P("Todos los equipos: usuario <b>cisco</b>, contraseña <b>cisco</b> (también el <i>enable secret</i>), "
           "telnet en las líneas vty. Un switch partido a la mitad funciona como dos switches porque cada mitad "
           "tiene solo sus dos VLAN y su propio trunk: no comparten ningún dominio de broadcast."),
         PageBreak(),

         Paragraph("3. Bitácora: lo que se hizo, en orden", H2),
         tbl([["Paso", "Qué se hizo", "Detalle / resultado"],
              ["1", "Análisis del enunciado", "9 redes, VLAN 310–380, router-on-a-stick, rutas estáticas, DNS y HTTP."],
              ["2", "Diseño VLSM", f"Bloque {g4.BLOCK}: {total} de 2048 direcciones (64,5 %). Excel con fórmulas."],
              ["3", "Recuperación de los routers",
               "Contraseñas desconocidas: arranque sin la Compact Flash → ROMMON → confreg 0x2142 → "
               "write erase → config-register 0x2102 → reload."],
              ["4", "Limpieza de switches",
               "delete flash:vlan.dat + write erase + reload. En los 2960-S con contraseña: botón MODE → "
               "boot loader (switch:) → flash_init → delete config.text, private-config.text y vlan.dat → boot."],
              ["5", "Intento de revivir un segundo 3560",
               "Se quedaba en switch: sin IOS. Se copió el IOS del 3560 bueno por TFTP a la laptop (17,6 MB, "
               "md5 914faad8…) y se intentó cargarlo por Xmodem. Diagnóstico: la flash está dañada (se deja "
               "formatear, pero cualquier escritura falla con «interrupted system call»). Se descartó."],
              ["6", "Configuración por consola, una vez por equipo",
               "Script que detecta las interfaces (2811 = FastEthernet), carga la configuración completa y guarda. "
               "Router1 traía una ruta por defecto y una IP vieja en Fa0/0: se eliminaron."],
              ["7", "Diseño final con 3 switches",
               "3560 = central; cada 2960 partido a la mitad = dos switches de acceso. El 2960-S #2 se reemplazó "
               "por un 2960-24TT y se reconfiguró según cómo quedó cableado."],
              ["8", "Cableado verificado con CDP",
               "Se detectaron y corrigieron: Fa0/24 del central sin enlace (Router3) y el trunk de Router2/Router3."],
              ["9", "Verificación", "Ping a los 7 equipos y 8 gateways (0 % pérdida); 6/6 gateways remotos desde "
                                    "cada router; trunks activos; evidencias en evidencias/."],
              ["10", "Servidores y panel", "DNS/HTTP en PowerShell para el PC Windows (sin instalar nada) y panel "
                                           "gráfico para cambiar de perfil, hacer ping y registrar resultados."],
              ["11", "Modificación del docente",
               "En SW0-1 puso SVI en todas sus VLAN; la Vlan310 con 172.16.4.130 (IP del servidor HTTP) "
               "dejó sin servicio la página. Se movió esa SVI a 172.16.4.189 y se limpió el ARP en Router0."]],
             [1.1 * cm, 4.3 * cm, 11 * cm]),
         PageBreak(),

         Paragraph("4. Direccionamiento (VLSM)", H2),
         P("Para cada red: n = ⌈log<sub>2</sub>(hosts + 2)⌉; tamaño 2<super>n</super>; útiles 2<super>n</super> − 2; "
           "prefijo 32 − n. Se asigna de mayor a menor para que cada subred quede alineada a su tamaño, sin huecos "
           "ni solapamientos. Las nueve redes suman 1320 direcciones; la potencia de 2 siguiente es 2048 = /21."),
         tbl([["Red", "Área", "VLAN", "Hosts", "Subred", "Gateway", "Router"]] +
             [[p["name"], AREA[p["name"]], p["vlan"] or "—", p["hosts"], p["net"],
               p["hl"][0] if p["vlan"] else "—", f"Router{p['rt']}" if p["vlan"] else "R5"] for p in plan],
             [1.1 * cm, 3.6 * cm, 1.3 * cm, 1.3 * cm, 3.2 * cm, 3 * cm, 2.9 * cm]),
         P(f"Reservadas: HTTP {g4.HTTP_IP}, DNS {g4.DNS_IP}, gestión SW0-1 {g4.acc_ip(0)[0]}, SW2-3 "
           f"{g4.acc_ip(1)[0]}; R5: routers .33–.36, central .37, laptop .38. PCs de prueba: red + 10. "
           "Libre para crecer: 172.16.5.40 – 172.16.7.255 (728 direcciones)."),

         Paragraph("5. VLAN, 802.1Q y router-on-a-stick", H2),
         P("Cada router tiene un solo cable hacia su switch de acceso (Fa0/0) configurado como trunk. En el router, "
           "Fa0/0 no tiene IP; se crean dos subinterfaces (Fa0/0.310, Fa0/0.320…) con <i>encapsulation dot1Q "
           "&lt;vlan&gt;</i> y la IP del gateway. El switch etiqueta cada trama con 4 bytes 802.1Q (VLAN ID de 12 "
           "bits) y el router sabe a qué subinterfaz pertenece. En el switch, el puerto hacia el router es "
           "<i>switchport mode trunk</i>, con <i>allowed vlan</i> limitado a sus dos VLAN y <i>nonegotiate</i> "
           "(sin DTP). Los puertos de PCs son <i>access</i> con <i>spanning-tree portfast</i>."),
         code("interface FastEthernet0/0.310\n encapsulation dot1Q 310\n ip address 172.16.4.129 255.255.255.192\n"
              "!  switch:\ninterface GigabitEthernet1/0/24\n switchport mode trunk\n"
              " switchport trunk allowed vlan 310,320\n switchport nonegotiate"),

         Paragraph("6. Red R5 y rutas estáticas", H2),
         P(f"Los cuatro Fa0/1 están en la red {net['R5']['net']}, a través del switch central (VLAN 300, sin "
           "usuarios). Cada router conoce sus 2 LAN y R5 como conectadas, y tiene 6 rutas estáticas hacia las "
           "LAN de los otros routers, con siguiente salto en la IP de tránsito del dueño. Como todos tienen las "
           "rutas hacia todos, las rutas de retorno existen."),
         code("Router0(config)# ip route 172.16.2.0 255.255.255.0 172.16.5.35   ! R7, VLAN 360, vía Router2\n"
              "Router0# show ip route static"),
         PageBreak(),

         Paragraph("7. Gestión, seguridad y servicios", H2),
         P("<b>Gestión:</b> los routers por su IP de tránsito (o cualquier gateway); el central por la SVI Vlan300; "
           "los 2960 por una IP reservada en una VLAN de usuario (SW0-1 en la 340, SW2-3 en la 380) con "
           "<i>ip default-gateway</i>. Ninguna SVI es gateway de usuarios y ningún switch enruta (<i>no ip "
           "routing</i>). <b>Acceso:</b> <i>username cisco privilege 15 secret cisco</i>, <i>enable secret</i> (hash "
           "MD5 tipo 5), <i>line vty 0 4 · login local · transport input telnet</i>."),
         P("<b>DNS:</b> servidor en R6 (172.16.4.2, VLAN 350, SW2-3 Fa0/1) con el registro A "
           "<i>www.industria.local → 172.16.4.130</i>. <b>HTTP:</b> servidor en R1 (172.16.4.130, VLAN 310, SW0-1 "
           "Gi1/0/1) con la página del grupo. En el PC Windows corren con PowerShell (servidor_g4.ps1) sin instalar "
           "nada; hay un respaldo en Python."),

         Paragraph("8. Herramientas que se construyeron", H2),
         tbl([["Herramienta", "Para qué"],
              ["g4.py plan / boot / push / verificar", "Plan y configs · configuración por consola · por telnet · "
                                                       "verificación de solo lectura con registro en .txt"],
              ["g4.py hosts / pc / perfiles / tabla", "Gestión de la laptop · laptop como PC de prueba · perfiles nmcli · tabla de IP"],
              ["panel_g4.py", "Panel gráfico: activar perfil, dónde conectar, ping en ventana, verificado y registro"],
              ["windows_servidor/", "DNS y HTTP para el PC Windows (.bat + PowerShell)"],
              ["tftp_rx.py · revivir_3560.py", "Copia del IOS por TFTP y carga por Xmodem (recuperación)"],
              ["informe.py · conexiones.py · comandos.py · desglose.py", "Generan los PDF desde los mismos datos"]],
             [6.2 * cm, 10.2 * cm]),

         Paragraph("9. Problemas encontrados y solución", H2),
         tbl([["Síntoma", "Causa", "Solución"],
              ["Router y switches con contraseña desconocida", "Configuración de otros grupos",
               "ROMMON 0x2142 (routers) y botón MODE (switches)"],
              ["3560 #2 en switch:, sin IOS", "IOS borrado y flash dañada", "Diagnóstico con fsck/format/mkdir; descartado"],
              ["Xmodem cancelaba en el primer bloque", "La flash no aceptaba escrituras", "No era el cable ni la velocidad"],
              ["Router1 con ruta 0.0.0.0 y IP en Fa0/0", "Restos de otra práctica", "no ip route … · no ip address"],
              ["Router3 sin conexión", "Cable de Fa0/1 al central (Fa0/24) sin enlace", "Cambio de cable; CDP lo confirmó"],
              ["Gateways 350/360 sin respuesta", "Fa0/0 de Router2 sin enlace al switch", "Cableado según la tabla"],
              ["El 2960 de 24 puertos usa Fa0/x", "Modelo distinto al 2960-S", "Reparto Fa0/1–12 y 13–24"],
              ["Página pide usuario/contraseña; SRV-HTTP no activa", "SVI Vlan310 del switch con 172.16.4.130 "
               "(IP duplicada, modificación del docente)", "Vlan310 → 172.16.4.189 · clear ip arp"],
              ["Ping cortado con Wi-Fi y Ethernet", "Dos interfaces activas", "Verificación offline con registro en .txt"]],
             [5 * cm, 5 * cm, 6.4 * cm]),
         PageBreak(),

         Paragraph("10. Preguntas probables y respuestas", H1)]

    q = [
        ("¿Por qué eligieron 172.16.0.0/21?",
         "Es privado (RFC 1918, histórica clase B). Las nueve redes, redondeadas a potencias de 2, suman 1320 "
         "direcciones; la menor potencia de 2 que las contiene es 2048 = 2<super>11</super>, o sea un /21. Un /22 "
         "(1024) no alcanza. Queda un 35 % libre para crecer."),
        ("¿Cómo calcularon el tamaño de cada subred?",
         "n = ⌈log<sub>2</sub>(hosts + 2)⌉: se suman 2 por la dirección de red y el broadcast. Ejemplo: R1 tiene 50 "
         "hosts → 52 → n = 6 → 64 direcciones, 62 útiles → /26 (255.255.255.192)."),
        ("¿Por qué se asigna de mayor a menor?",
         "Así cada subred empieza en un múltiplo de su tamaño (queda alineada) y no se producen huecos ni "
         "solapamientos. Si se empezara por las pequeñas, una red grande podría no caber alineada."),
        ("¿Por qué R5 es /29 y no /30?",
         "R5 tiene 4 routers. Un /30 solo da 2 direcciones útiles; un /29 da 6: 4 routers, la SVI del central y la "
         "laptop de gestión."),
        ("Dé la red, el primer host, el último y el broadcast de R2.",
         "172.16.0.0/23: primer host 172.16.0.1 (gateway), último 172.16.1.254, broadcast 172.16.1.255, máscara "
         "255.255.254.0."),
        ("¿Qué es router-on-a-stick?",
         "Un solo enlace físico entre el router y el switch, configurado como trunk 802.1Q, y una subinterfaz por "
         "VLAN en el router. El router enruta entre VLAN usando ese único cable."),
        ("¿Qué hace «encapsulation dot1Q 310»?",
         "Asocia la subinterfaz a la VLAN 310: el router acepta las tramas con etiqueta 310 y etiqueta con 310 lo "
         "que envía por esa subinterfaz."),
        ("¿Qué es 802.1Q?",
         "El estándar de VLAN etiquetadas: inserta 4 bytes en la trama Ethernet, con un VLAN ID de 12 bits "
         "(1–4094) y la prioridad 802.1p."),
        ("¿Por qué «switchport trunk allowed vlan» y «nonegotiate»?",
         "Allowed limita el trunk a las dos VLAN de ese router (menos tráfico y más aislamiento). Nonegotiate "
         "desactiva DTP: el router no habla DTP y así el trunk queda fijo, lo cual es más seguro."),
        ("¿Cuál es la VLAN nativa y por qué no importa aquí?",
         "La VLAN 1 (por defecto). Todo el tráfico de usuarios viaja etiquetado en las subinterfaces, así que por "
         "la nativa no pasa nada de las redes del examen."),
        ("¿Por qué el 3560 necesita «switchport trunk encapsulation dot1q» y el 2960 no?",
         "El 3560 soporta ISL y 802.1Q, así que hay que elegir. El 2960 solo soporta 802.1Q."),
        ("¿Por qué un 2960 partido a la mitad cuenta como dos switches?",
         "Cada mitad tiene solo sus dos VLAN y su propio trunk hacia su router. Las VLAN son dominios de broadcast "
         "separados, así que las mitades no se ven entre sí en capa 2: el tráfico entre ellas pasa por los "
         "routers, como si fueran switches distintos."),
        ("¿Para qué sirve la VLAN 300 en el switch central?",
         "Es el dominio de capa 2 de la red de tránsito R5: une los cuatro Fa0/1 de los routers. Está separada de "
         "las VLAN de usuario y no tiene PCs."),
        ("Describa el camino de un ping de PC-R2 (VLAN 320) a PC-R9 (VLAN 380).",
         "PC-R2 → su gateway 172.16.0.1 (Router0 Fa0/0.320, por el trunk de SW0-1) → Router0 consulta su tabla: "
         "172.16.5.0/27 vía 172.16.5.36 → sale por Fa0/1 a la VLAN 300 del central → Router3 Fa0/1 → Fa0/0.380 → "
         "trunk de SW2-3 → PC-R9. La respuesta vuelve por la ruta de Router3 hacia 172.16.0.0/23 vía 172.16.5.33."),
        ("¿Qué pasa si falta la ruta de retorno?",
         "El paquete llega al destino, pero la respuesta no tiene ruta y se descarta: el ping falla aunque la ida "
         "funcione. Se diagnostica con show ip route en los dos extremos."),
        ("¿Cuántas rutas estáticas tiene cada router y por qué?",
         "Seis: hay ocho LAN, dos son propias (conectadas) y R5 también es conectada. Faltan las seis de los otros "
         "tres routers."),
        ("¿Qué significan C, L y S en show ip route?",
         "C = red directamente conectada, L = la IP propia de la interfaz (/32), S = ruta estática."),
        ("¿Por qué rutas estáticas y no OSPF?",
         "El enunciado lo prohíbe. Además, en una topología pequeña y fija son simples y predecibles (distancia "
         "administrativa 1). Su desventaja es que no se adaptan solas si cae un enlace."),
        ("¿Por qué el siguiente salto es una IP de R5?",
         "Porque R5 es la única red compartida y directamente conectada entre todos los routers: el siguiente "
         "salto tiene que ser alcanzable directamente."),
        ("¿Por qué ningún gateway está en una SVI de los switches?",
         "Lo exige el enunciado: los switches trabajan en capa 2 (no ip routing). Las SVI solo sirven para "
         "gestionarlos; quien enruta son los routers."),
        ("¿Para qué sirve «ip default-gateway» en un switch?",
         "Para que el switch, que no enruta, pueda responder a la gestión (telnet, ping) desde otras redes: le "
         "dice a qué router mandar lo que no es de su red."),
        ("¿Qué es un registro A y cómo se prueba?",
         "Asocia un nombre a una IPv4: www.industria.local → 172.16.4.130. Se prueba con nslookup "
         "www.industria.local; luego se abre http://www.industria.local en el navegador."),
        ("¿Por qué el DNS está en R6 y el HTTP en R1?",
         "Lo pide el enunciado y obliga a que la resolución y el acceso crucen routers: se prueban a la vez el "
         "enrutamiento, el DNS y el HTTP."),
        ("¿Qué puerto usa DNS? ¿Y HTTP?",
         "DNS: UDP 53 (TCP 53 para respuestas grandes). HTTP: TCP 80. Por eso se abren en el firewall del Windows, "
         "junto con ICMP para el ping."),
        ("¿Cuál es la diferencia entre running-config y startup-config?",
         "La running está en RAM (lo que funciona ahora); la startup está en NVRAM (lo que carga al encender). "
         "Con write memory o copy running-config startup-config se guarda."),
        ("¿Cómo recuperaron la contraseña de un router?",
         "Se entra a ROMMON (arrancando sin la Compact Flash o con Break), se pone confreg 0x2142 para ignorar la "
         "startup-config, se arranca, se borra o cambia la configuración y se vuelve a config-register 0x2102."),
        ("¿Y la de un switch Catalyst?",
         "Botón MODE al encender → boot loader (switch:) → flash_init → se borra o renombra config.text (y "
         "vlan.dat) → boot. Arranca sin contraseña."),
        ("¿Por qué hay que borrar vlan.dat?",
         "Las VLAN y el modo VTP se guardan en vlan.dat, no en la startup-config: write erase solo no las borra."),
        ("¿Qué pasó con el tercer 3560?",
         "No tenía IOS. Se copió el IOS desde el otro 3560 por TFTP y se intentó cargar por Xmodem por consola, "
         "pero la flash está dañada: se deja formatear, pero rechaza cualquier escritura. No es recuperable por "
         "software."),
        ("¿Enable secret o enable password?",
         "Enable secret guarda la clave con hash MD5 (tipo 5); enable password la deja en texto plano o con el "
         "cifrado débil tipo 7. Se usa secret."),
        ("¿Por qué telnet y no SSH?",
         "Por simplicidad en el laboratorio y porque no todos los IOS traen criptografía. En producción se usaría "
         "SSH (ip domain-name, crypto key generate rsa, transport input ssh)."),
        ("¿Qué es CDP y para qué lo usaron?",
         "Cisco Discovery Protocol: cada equipo anuncia su nombre, modelo y puerto a sus vecinos directos. Con "
         "show cdp neighbors se comprobó qué cable va a qué puerto."),
        ("¿Para qué spanning-tree portfast en los puertos de PCs?",
         "El puerto pasa directo a forwarding, sin esperar los ~30 s de listening/learning de STP. Solo se usa en "
         "puertos de equipos finales, nunca entre switches."),
        ("Cambie el PC de la VLAN 370 a la 380 y restaure.",
         "SW2-3(config)# interface FastEthernet0/13 → switchport access vlan 380 → show vlan brief. El PC debe "
         "tomar una IP de R9 (172.16.5.x/27, gateway 172.16.5.1). Para restaurar: switchport access vlan 370."),
        ("Corrija una ruta mal configurada.",
         "show ip route static para ver el siguiente salto equivocado → no ip route &lt;red&gt; &lt;máscara&gt; "
         "&lt;salto malo&gt; → ip route &lt;red&gt; &lt;máscara&gt; &lt;salto correcto&gt; → ping → write memory."),
        ("Si mañana hubiera una red nueva de 100 hosts, ¿dónde iría?",
         "Necesita 128 direcciones (/25). El primer /25 libre y alineado es 172.16.5.128/25 (172.16.5.129–.254), "
         "dentro del mismo /21, sin tocar las demás."),
        ("¿Qué pasó cuando el profesor puso 172.16.4.130 en el switch y cómo lo resolvieron?",
         "Esa es la IP del servidor HTTP, así que quedó duplicada en la VLAN 310: NetworkManager no dejaba activar "
         "el perfil SRV-HTTP (detectó que otro equipo ya la tenía) y el navegador llegaba a la página web del switch, "
         "que pide usuario y contraseña. Se identificó con el MAC del conflicto y show ip interface brief en SW0-1. "
         "Se movió la SVI Vlan310 a 172.16.4.189, se guardó y se borró la entrada ARP vieja en Router0 "
         "(clear ip arp 172.16.4.130). La lección: toda IP de un switch debe estar reservada en el plan."),
        ("¿Cómo saben que todo funciona?",
         "Ping desde la laptop a los 7 equipos y a los 8 gateways (0 % de pérdida), ping desde cada router a los "
         "gateways de los otros (100 %), show interfaces trunk, show vlan brief y show ip route en cada equipo. "
         "Todo queda en evidencias/ y en el anexo del informe."),
    ]
    s += [qa(i + 1, a, b) for i, (a, b) in enumerate(q)]
    SimpleDocTemplate(out, pagesize=letter, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.8 * cm,
                      bottomMargin=1.8 * cm, title="Desglose G4").build(s, onFirstPage=footer, onLaterPages=footer)
    print(out)


if __name__ == "__main__":
    build()
