# Estructuras globales
actividades = []  # Vector de letras de actividades
matriz_adyacencia = []  # Matriz nxn de duración/relaciones

# Opción 1: Captura de Actividades
def capturar_actividades():
    while True:
        act = input("Ingrese la letra de la actividad (o 'fin' para terminar): ").upper()
        if act == 'FIN':
            break
        if act not in actividades:
            actividades.append(act)
        else:
            print("La actividad ya fue registrada.")
    actualizar_matriz()

def actualizar_matriz():
    n = len(actividades)
    global matriz_adyacencia
    matriz_adyacencia = [[0]*n for _ in range(n)]

# Opción 2: Captura de Duración y Relaciones
def capturar_duraciones():
    print("Ingrese al menos 15 relaciones (actividad origen, actividad destino, duración)")
    
    actividades_iniciales = [str(matriz_adyacencia[0])]  # Aquí puedes incluir más si lo deseas
    count = 0

    while count < 15:
        origen = input("Actividad origen: ").upper()
        destino = input("Actividad destino: ").upper()

        if destino in actividades_iniciales:
            print(f"No se puede asignar una relación hacia {destino} porque es una actividad inicial.")
            continue

        if origen in actividades and destino in actividades and origen != destino:
            try:
                duracion = int(input("Duración: "))
            except ValueError:
                print("Duración inválida.")
                continue

            i, j = actividades.index(origen), actividades.index(destino)
            if matriz_adyacencia[i][j] == 0:
                matriz_adyacencia[i][j] = duracion
                count += 1
            else:
                print("La relación ya existe.")
        else:
            print("Actividades no válidas.")

# Opción 3: Matriz de Relaciones
def mostrar_matriz():
    print("\nMatriz de Adyacencia (duraciones):")
    print("   ", "  ".join(actividades))
    for i, fila in enumerate(matriz_adyacencia):
        print(actividades[i], fila)

# Opción 4: Actividades y Conexiones
def mostrar_conexiones():
    for i in range(len(actividades)):
        conexiones = []
        for j in range(len(actividades)):
            if matriz_adyacencia[i][j] > 0:
                conexiones.append(f"{actividades[j]}({matriz_adyacencia[i][j]})")
        print(f"{actividades[i]} se conecta con: {', '.join(conexiones)}")

# Opción 5: Notación Orden y Cardinalidad
def mostrar_orden_y_cardinalidad():
    for i in range(len(actividades)):
        entrada = sum(1 for j in range(len(actividades)) if matriz_adyacencia[j][i] > 0)
        salida = sum(1 for j in range(len(actividades)) if matriz_adyacencia[i][j] > 0)
        print(f"Actividad {actividades[i]}: Entrada = {entrada}, Salida = {salida}, Orden = {entrada + salida}")

# Opción 6: Búsqueda de Actividades
def buscar_actividad():
    act = input("Actividad a buscar: ").upper()
    if act in actividades:
        i = actividades.index(act)
        print(f"{act} encontrada. Conexiones directas:")
        for j in range(len(actividades)):
            if matriz_adyacencia[i][j] > 0:
                print(f"- Con {actividades[j]} duración: {matriz_adyacencia[i][j]}")
    else:
        print("Actividad no encontrada.")

# Opción 7: Recorrido y Ruta Mínima (Dijkstra)
def dijkstra():
    inicio = input("Actividad origen: ").upper()
    if inicio not in actividades:
        print("Actividad no válida.")
        return
    n = len(actividades)
    dist = [float('inf')] * n
    visitado = [False] * n
    origen = actividades.index(inicio)
    dist[origen] = 0

    for _ in range(n):
        u = min((dist[i], i) for i in range(n) if not visitado[i])[1]
        visitado[u] = True
        for v in range(n):
            if matriz_adyacencia[u][v] and not visitado[v]:
                nueva_dist = dist[u] + matriz_adyacencia[u][v]
                if nueva_dist < dist[v]:
                    dist[v] = nueva_dist

    print("Distancias mínimas desde", inicio)
    for i in range(n):
        print(f"{inicio} -> {actividades[i]} = {dist[i]}")

# Menú principal
def menu():
    while True:
        print("\n--- Menú Grafo Proyectos ---")
        print("1. Captura de Actividades")
        print("2. Captura de Duración y Relaciones")
        print("3. Mostrar Matriz de Relaciones")
        print("4. Mostrar Conexiones")
        print("5. Notación y Cardinalidad")
        print("6. Buscar Actividad")
        print("7. Recorrido y Ruta Mínima (Dijkstra)")
        print("8. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == '1':
            capturar_actividades()
        elif opcion == '2':
            capturar_duraciones()
        elif opcion == '3':
            mostrar_matriz()
        elif opcion == '4':
            mostrar_conexiones()
        elif opcion == '5':
            mostrar_orden_y_cardinalidad()
        elif opcion == '6':
            buscar_actividad()
        elif opcion == '7':
            dijkstra()
        elif opcion == '8':
            break
        else:
            print("Opción inválida.")

# Ejecutar menú
menu()
