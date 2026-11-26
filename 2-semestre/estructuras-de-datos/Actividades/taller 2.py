import random

def mostrar_vector(vector):
    """Muestra los elementos de un vector."""
    for elemento in vector:
        print(elemento, end=" ")
    print()

def shell_sort(vector, descendente=False):
    """Ordena un vector usando el método Shell."""
    n = len(vector)
    intervalo = n // 2
    while intervalo > 0:
        for i in range(intervalo, n):
            temp = vector[i]
            j = i
            while j >= intervalo and (
                (descendente and vector[j - intervalo] < temp) or
                (not descendente and vector[j - intervalo] > temp)
            ):
                vector[j] = vector[j - intervalo]
                j -= intervalo
            vector[j] = temp
        intervalo //= 2

# *** Programa Principal ***
def problema1():
    n = int(input("Ingrese la cantidad de elementos del vector: "))
    vector_original = [random.randint(1, 100) for _ in range(n)]  # Llenar con aleatorios
    matriz_resultante = [[0] * n for _ in range(2)]  # Matriz 2xN

    print("Vector original:")
    mostrar_vector(vector_original)

    # Ordenar ascendentemente y llenar la primera fila
    vector_ascendente = vector_original[:]  # Copia del vector
    shell_sort(vector_ascendente)
    matriz_resultante[0] = vector_ascendente

    # Ordenar descendentemente y llenar la segunda fila
    vector_descendente = vector_original[:]  # Otra copia
    shell_sort(vector_descendente, descendente=True)
    matriz_resultante[1] = vector_descendente

    print("Matriz ordenada:")
    for fila in matriz_resultante:
        mostrar_vector(fila)

def mostrar_matriz_aerolineas(matriz, aerolineas, ciudades):
    """Muestra la matriz de aerolíneas con encabezados."""

    print("Aerolínea\t", end="")
    for ciudad in ciudades:
        print(ciudad, "\t", end="")
    print("Total")

    for i in range(len(matriz)):
        print(aerolineas[i], "\t", end="")
        total_fila = 0
        for j in range(len(matriz[0])):
            print(matriz[i][j], "\t", end="")
            total_fila += matriz[i][j]
        print(total_fila)

def burbuja_optimizada_aerolineas(matriz, aerolineas):
    """Ordena la matriz de aerolíneas por total de pasajeros (descendente)."""

    n_filas = len(matriz)
    n_columnas = len(matriz[0])
    cambio = True
    for i in range(n_filas - 1):
        if not cambio:
            break
        cambio = False
        for j in range(n_filas - 1 - i):
            total_fila_actual = sum(matriz[j])
            total_fila_siguiente = sum(matriz[j + 1])
            if total_fila_actual < total_fila_siguiente:
                # Intercambiar filas
                matriz[j], matriz[j + 1] = matriz[j + 1][:], matriz[j][:]  # Deep copy
                aerolineas[j], aerolineas[j + 1] = aerolineas[j + 1], aerolineas[j]
                cambio = True

def problema2():
    aerolineas = ["Avianca", "Latam", "Satena", "Wingo"]
    ciudades = ["Bogotá", "Cali", "Medellín", "Pereira", "Armenia", "Santa Marta"]
    matriz_pasajeros = [[random.randint(100, 500) for _ in range(len(ciudades))] for _ in range(len(aerolineas))]

    print("Matriz Original de Pasajeros:")
    mostrar_matriz_aerolineas(matriz_pasajeros, aerolineas, ciudades)

    burbuja_optimizada_aerolineas(matriz_pasajeros, aerolineas)

    print("\nListado Ordenado por Total de Pasajeros (Descendente):")
    mostrar_matriz_aerolineas(matriz_pasajeros, aerolineas, ciudades)


def mostrar_matriz(matriz):
    """Muestra una matriz."""
    for fila in matriz:
        for elemento in fila:
            print(elemento, end="\t")
        print()

def ordenar_diagonal_intercambio(matriz):
    """Ordena la diagonal principal de una matriz cuadrada."""

    n = len(matriz)
    for i in range(n):
        for j in range(i + 1, n):
            if matriz[i][i] > matriz[j][j]:
                matriz[i][i], matriz[j][j] = matriz[j][j], matriz[i][i]

def problema3():
    n = int(input("Ingrese el tamaño de la matriz cuadrada: "))
    matriz = [[random.randint(1, 100) for _ in range(n)] for _ in range(n)]

    print("Matriz original:")
    mostrar_matriz(matriz)

    ordenar_diagonal_intercambio(matriz)

    print("\nMatriz con diagonal ordenada:")
    mostrar_matriz(matriz)


def mostrar_cartas(cartas):
    """Muestra las cartas, representando números con figuras."""

    representacion = {1: "A", 11: "J", 12: "Q", 13: "K"}
    for carta in cartas:
        print(representacion.get(carta, str(carta)), end=" ")
    print()

def insercion_directa(cartas):
    """Ordena un vector de cartas usando el método de inserción directa."""

    n = len(cartas)
    for i in range(1, n):
        clave = cartas[i]
        j = i - 1
        while j >= 0 and cartas[j] > clave:
            cartas[j + 1] = cartas[j]
            j -= 1
        cartas[j + 1] = clave

def problema4():
    cartas = [i for i in range(1, 14)]  # 1 to 13 representing A to K
    random.shuffle(cartas)  # Desordena las cartas

    print("Cartas en desorden:")
    mostrar_cartas(cartas)

    insercion_directa(cartas)

    print("\nCartas ordenadas:")
    mostrar_cartas(cartas)


def mostrar_matriz_estudiantes(matriz):
    """Muestra la matriz de estudiantes (código y apellido)."""
    print("Código\tApellido")
    for fila in matriz:
        print(f"{fila[0]}\t{fila[1]}")

def seleccion_ordenar_codigo(matriz):
    """Ordena la matriz por código de estudiante."""

    n = len(matriz)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if matriz[j][0] < matriz[min_idx][0]:
                min_idx = j
        matriz[i], matriz[min_idx] = matriz[min_idx], matriz[i]

def seleccion_ordenar_apellido(matriz):
    """Ordena la matriz por apellido."""

    n = len(matriz)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if matriz[j][1] < matriz[min_idx][1]:
                min_idx = j
        matriz[i], matriz[min_idx] = matriz[min_idx], matriz[i]

def problema5():
    n = int(input("Ingrese el número de estudiantes: "))
    matriz_estudiantes = []
    for _ in range(n):
        codigo = random.randint(1000, 9999)  # Códigos aleatorios de 4 dígitos
        apellido = f"Apellido{random.randint(1, n)}"  # Apellidos aleatorios
        matriz_estudiantes.append([codigo, apellido])

    while True:
        print("\nOpciones de ordenamiento:")
        print("1. Ordenar por código")
        print("2. Ordenar por apellido")
        print("3. Salir")
        opcion = input("Ingrese la opción: ")

        if opcion == "1":
            seleccion_ordenar_codigo(matriz_estudiantes)
            mostrar_matriz_estudiantes(matriz_estudiantes)
        elif opcion == "2":
            seleccion_ordenar_apellido(matriz_estudiantes)
            mostrar_matriz_estudiantes(matriz_estudiantes)
        elif opcion == "3":
            break
        else:
            print("Opción inválida.")


def mostrar_vector(vector):
    """Muestra un vector."""

    for elemento in vector:
        print(elemento, end=" ")
    print()

def radix_sort_descendente(vector):
    """Ordena un vector de forma descendente usando Radix Sort."""

    RADIX = 10
    maxLength = False
    tmp, placement = -1, 1

    while not maxLength:
        maxLength = True
        buckets = [list() for _ in range(RADIX)]

        for i in vector:
            tmp = i // placement
            buckets[RADIX - 1 - tmp % RADIX].append(i)  # Descendente: RADIX - 1 - ...
            if maxLength and tmp > 0:
                maxLength = False

        a = 0
        for b in range(RADIX):
            buck = buckets[b]
            for i in buck:
                vector[a] = i
                a += 1
        placement *= RADIX
    return vector

def insercion_lineal_descendente(vector):
    """Ordena un vector de forma descendente usando Inserción Lineal."""

    n = len(vector)
    for i in range(1, n):
        clave = vector[i]
        j = i - 1
        while j >= 0 and vector[j] < clave:  # Descendente: vector[j] < clave
            vector[j + 1] = vector[j]
            j -= 1
        vector[j + 1] = clave
    return vector

def shell_sort_descendente(vector):
    """Ordena un vector de forma descendente usando Shell Sort."""

    n = len(vector)
    intervalo = n // 2
    while intervalo > 0:
        for i in range(intervalo, n):
            temp = vector[i]
            j = i
            while j >= intervalo and vector[j - intervalo] < temp:  # Descendente: < temp
                vector[j] = vector[j - intervalo]
                j -= intervalo
            vector[j] = temp
        intervalo //= 2
    return vector

def problema6():
    n = int(input("Ingrese el tamaño del vector: "))
    vector_original = [random.randint(1, 1000) for _ in range(n)]

    print("Vector original:")
    mostrar_vector(vector_original)

    vector_radix = vector_original[:]
    vector_radix_ordenado = radix_sort_descendente(vector_radix)
    print("\nVector ordenado con Radix Sort (Descendente):")
    mostrar_vector(vector_radix_ordenado)
    print("Complejidad: O(nk) (n: elementos, k: dígitos)")

    vector_insercion = vector_original[:]
    vector_insercion_ordenado = insercion_lineal_descendente(vector_insercion)
    print("\nVector ordenado con Inserción Lineal (Descendente):")
    mostrar_vector(vector_insercion_ordenado)
    print("Complejidad: O(n^2)")

    vector_shell = vector_original[:]
    vector_shell_ordenado = shell_sort_descendente(vector_shell)
    print("\nVector ordenado con Shell Sort (Descendente):")
    mostrar_vector(vector_shell_ordenado)
    print("Complejidad: O(n log^2 n) en el peor caso")



def mostrar_matriz(matriz):
    """Muestra una matriz."""

    for fila in matriz:
        for elemento in fila:
            print(elemento, end="\t")
        print()

def busqueda_secuencial_primera(matriz, valor_buscado):
    """Busca la primera aparición de un valor en la matriz."""

    for i in range(len(matriz)):
        for j in range(len(matriz[0])):
            if matriz[i][j] == valor_buscado:
                return True, i, j
    return False, -1, -1

def busqueda_secuencial_conteo(matriz, valor_buscado):
    """Busca un valor en la matriz y cuenta sus apariciones."""

    contador = 0
    posiciones = []
    for i in range(len(matriz)):
        for j in range(len(matriz[0])):
            if matriz[i][j] == valor_buscado:
                contador += 1
                posiciones.append((i, j))
    return contador, posiciones

def problema7():
    n = int(input("Ingrese el número de filas de la matriz: "))
    matriz = [[random.randint(1, 100) for _ in range(2)] for _ in range(n)]  # Matriz de 2 columnas

    print("Matriz:")
    mostrar_matriz(matriz)

    valor_a_buscar = int(input("Ingrese el valor a buscar: "))

    # Búsqueda de la primera aparición
    encontrado, fila, columna = busqueda_secuencial_primera(matriz, valor_a_buscar)
    if encontrado:
        print(f"\nEl valor {valor_a_buscar} se encontró en la posición (fila: {fila}, columna: {columna})")
    else:
        print(f"\nEl valor {valor_a_buscar} no se encontró en la matriz.")

    # Búsqueda con conteo
    conteo, posiciones = busqueda_secuencial_conteo(matriz, valor_a_buscar)
    print(f"\nEl valor {valor_a_buscar} se encontró {conteo} veces en las posiciones: {posiciones}")


def mostrar_vector(vector):
    """Muestra un vector."""

    for elemento in vector:
        print(elemento, end=" ")
    print()

def insercion_lineal_descendente(vector):
    """Ordena un vector de forma descendente usando Inserción Lineal."""

    n = len(vector)
    for i in range(1, n):
        clave = vector[i]
        j = i - 1
        while j >= 0 and vector[j] < clave:
            vector[j + 1] = vector[j]
            j -= 1
        vector[j + 1] = clave
    return vector

def busqueda_binaria(vector, valor_buscado):
    """Realiza la búsqueda binaria en un vector ordenado descendentemente."""

    izquierda = 0
    derecha = len(vector) - 1
    comparaciones = 0

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        comparaciones += 1

        if vector[medio] == valor_buscado:
            return True, medio, comparaciones
        elif vector[medio] < valor_buscado:
            derecha = medio - 1
        else:
            izquierda = medio + 1

    return False, -1, comparaciones

def problema8():
    n = int(input("Ingrese el tamaño del vector: "))
    vector = [random.randint(1, 100) for _ in range(n)]

    print("Vector original:")
    mostrar_vector(vector)

    vector_ordenado = insercion_lineal_descendente(vector[:])  # Ordenar descendente
    print("\nVector ordenado descendentemente:")
    mostrar_vector(vector_ordenado)

    valor_a_buscar = int(input("Ingrese el valor a buscar: "))

    encontrado, posicion, comparaciones = busqueda_binaria(vector_ordenado, valor_a_buscar)

    if encontrado:
        print(f"\nValor {valor_a_buscar} encontrado en la posición {posicion + 1} (índice {posicion})")
    else:
        print(f"\nValor {valor_a_buscar} no encontrado")
    print(f"Número de comparaciones realizadas: {comparaciones}")


def generar_nuip(apellidos, nombres, cedula):
    """Genera un NUIP a partir de los datos."""

    inicial_apellido = apellidos[0] if apellidos else "X"
    inicial_nombre = nombres[0] if nombres else "Y"
    ultimos_digitos_cedula = str(cedula)[-3:] if cedula > 99 else "000"
    return f"{inicial_apellido}{inicial_nombre}{ultimos_digitos_cedula}"

class Pila:
    """Implementa una Pila."""

    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.items = [None] * capacidad
        self.tope = -1

    def vacia(self):
        return self.tope == -1

    def llena(self):
        return self.tope == self.capacidad - 1

    def tamano(self):
        return self.tope + 1

    def mostrar(self):
        if self.vacia():
            print("Pila vacía")
        else:
            for i in range(self.tope, -1, -1):
                print(self.items[i])

    def apilar(self, x):
        if self.llena():
            print("Error: Pila llena")
        else:
            self.tope += 1
            self.items[self.tope] = x

    def desapilar(self):
        if self.vacia():
            print("Error: Pila vacía")
            return None
        else:
            elemento = self.items[self.tope]
            self.items[self.tope] = None
            self.tope -= 1
            return elemento

    def leer_tope(self):
        if self.vacia():
            print("Error: Pila vacía")
            return None
        else:
            return self.items[self.tope]

def problema9():
    n = int(input("Ingrese el número de personas: "))
    matriz_personas = []
    for _ in range(n):
        apellidos = f"Apellido{random.randint(1, n)}"
        nombres = f"Nombre{random.randint(1, n)}"
        cedula = random.randint(1000000, 9999999)
        matriz_personas.append([apellidos, nombres, cedula])

    pila_nuip = Pila(n)

    for persona in matriz_personas:
        nuip = generar_nuip(persona[0], persona[1], persona[2])
        pila_nuip.apilar(nuip)

    print("\nNUIPs generados y almacenados en la Pila:")
    pila_nuip.mostrar()

    print("\nDesapilando y mostrando:")
    while not pila_nuip.vacia():
        print(pila_nuip.desapilar())

def es_palindromo_con_pilas(frase):
    """Determina si una frase es un palíndromo usando Pilas."""

    frase_sin_espacios = "".join(frase.split()).lower()
    n = len(frase_sin_espacios)
    pila = []
    vector_original = []
    vector_copia = [""] * n

    # Apilar la frase original
    for caracter in frase_sin_espacios:
        pila.append(caracter)
        vector_original.append(caracter)

    # Desapilar y crear la frase inversa
    for i in range(n):
        vector_copia[i] = pila.pop()

    # Comparar los vectores
    return vector_original == vector_copia

def problema10():
    frase = input("Ingrese una frase: ")

    if es_palindromo_con_pilas(frase):
        print("La frase es un palíndromo.")
    else:
        print("La frase no es un palíndromo.")

class ColaFerreteria:
    """Implementa una cola para la ferretería."""

    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.items = [None] * capacidad
        self.frente = 0
        self.final = -1
        self.tamano = 0

    def vacia(self):
        return self.tamano == 0

    def llena(self):
        return self.tamano == self.capacidad

    def tamano_cola(self):
        return self.tamano

    def peek(self):
        if self.vacia():
            return None
        return self.items[self.frente]

    def encolar(self, cedula):
        if self.llena():
            print("La cola está llena.")
        else:
            self.final = (self.final + 1) % self.capacidad  # Circular
            self.items[self.final] = cedula
            self.tamano += 1
            print(f"Cédula {cedula} agregada a la cola.")

    def desencolar(self):
        if self.vacia():
            print("La cola está vacía.")
            return None
        else:
            cedula = self.items[self.frente]
            self.items[self.frente] = None
            self.frente = (self.frente + 1) % self.capacidad  # Circular
            self.tamano -= 1
            print(f"Se atiende a la cédula: {cedula}")
            return cedula

    def mostrar_cola(self):
        if self.vacia():
            print("La cola está vacía.")
        else:
            print("Cola de pedidos:")
            indice = self.frente
            for _ in range(self.tamano):
                print(self.items[indice])
                indice = (indice + 1) % self.capacidad

def problema11():
    capacidad_cola = int(input("Ingrese la capacidad máxima de la cola: "))
    cola = ColaFerreteria(capacidad_cola)

    while True:
        print("\n--- Menú de Ferretería ---")
        print("1. Asignar turno (recibir cédula)")
        print("2. Reporte de pedidos (mostrar cola)")
        print("3. Despachar pedido (atender siguiente)")
        print("4. Salir")

        opcion = input("Ingrese la opción: ")

        if opcion == "1":
            cedula = input("Ingrese la cédula del cliente: ")
            cola.encolar(cedula)
        elif opcion == "2":
            cola.mostrar_cola()
        elif opcion == "3":
            cola.desencolar()
        elif opcion == "4":
            break
        else:
            print("Opción inválida.")

class Nodo:
    """Implementa un nodo para una lista enlazada."""

    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class ListaMarcas:
    """Implementa una lista enlazada de marcas."""

    def __init__(self):
        self.cabeza = None

    def insertar_marca(self, marca):
        nuevo_nodo = Nodo(marca)
        if not self.cabeza:
            self.cabeza = nuevo_nodo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo_nodo
        print(f"Marca '{marca}' insertada.")

    def buscar_marca(self, marca):
        actual = self.cabeza
        posicion = 1
        while actual:
            if actual.dato == marca:
                print(f"Marca '{marca}' encontrada en la posición {posicion}.")
                return
            actual = actual.siguiente
            posicion += 1
        print(f"Marca '{marca}' no encontrada.")

    def eliminar_marca(self, marca):
        if not self.cabeza:
            print("Lista vacía. No se puede eliminar.")
            return

        if self.cabeza.dato == marca:
            self.cabeza = self.cabeza.siguiente
            print(f"Marca '{marca}' eliminada.")
            return

        actual = self.cabeza
        anterior = None
        while actual:
            if actual.dato == marca:
                anterior.siguiente = actual.siguiente
                print(f"Marca '{marca}' eliminada.")
                return
            anterior = actual
            actual = actual.siguiente

        print(f"Marca '{marca}' no encontrada. No se pudo eliminar.")

    def mostrar_marcas(self):
        actual = self.cabeza
        if not actual:
            print("Lista vacía.")
            return
        print("Marcas en la lista:")
        while actual:
            print(actual.dato)
            actual = actual.siguiente

def problema12():
    lista_marcas = ListaMarcas()

    while True:
        print("\n--- Menú de Marcas ---")
        print("1. Insertar marca")
        print("2. Buscar marca")
        print("3. Eliminar marca")
        print("4. Mostrar marcas")
        print("9. Fin del programa")

        opcion = input("Ingrese la opción: ")

        if opcion == "1":
            marca = input("Ingrese la marca a insertar: ")
            lista_marcas.insertar_marca(marca)
        elif opcion == "2":
            marca = input("Ingrese la marca a buscar: ")
            lista_marcas.buscar_marca(marca)
        elif opcion == "3":
            marca = input("Ingrese la marca a eliminar: ")
            lista_marcas.eliminar_marca(marca)
        elif opcion == "4":
            lista_marcas.mostrar_marcas()
        elif opcion == "9":
            break
        else:
            print("Opción inválida.")

class ColaImpresion:
    """Implementa una cola de impresión."""

    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.archivos = [None] * capacidad
        self.frente = 0
        self.final = -1
        self.tamano = 0

    def esta_vacia(self):
        return self.tamano == 0

    def esta_llena(self):
        return self.tamano == self.capacidad

    def adicionar_trabajo(self, nombre_archivo):
        if self.esta_llena():
            print("La cola de impresión está llena.")
        else:
            self.final = (self.final + 1) % self.capacidad
            self.archivos[self.final] = nombre_archivo
            self.tamano += 1
            print(f"Archivo '{nombre_archivo}' añadido a la cola.")

    def imprimir_trabajo(self):
        if self.esta_vacia():
            print("No hay trabajos en la cola.")
        else:
            archivo_impreso = self.archivos[self.frente]
            self.archivos[self.frente] = None
            self.frente = (self.frente + 1) % self.capacidad
            self.tamano -= 1
            print(f"Imprimiendo archivo: {archivo_impreso}")

    def mostrar_trabajos(self):
        if self.esta_vacia():
            print("No hay trabajos en la cola.")
        else:
            print("Trabajos en la cola:")
            indice = self.frente
            for _ in range(self.tamano):
                print(self.archivos[indice])
                indice = (indice + 1) % self.capacidad

def problema13():
    capacidad_cola = int(input("Ingrese la capacidad de la cola de impresión: "))
    cola_impresion = ColaImpresion(capacidad_cola)

    while True:
        print("\n--- Cola de Impresión ---")
        print("1. Adicionar un trabajo a la cola")
        print("2. Imprimir un trabajo de la cola")
        print("3. Mostrar los trabajos en la cola")
        print("4. Verificar si la cola está vacía o llena")
        print("9. Fin del programa")

        opcion = input("Ingrese la opción: ")

        if opcion == "1":
            nombre_archivo = input("Ingrese el nombre del archivo a imprimir: ")
            cola_impresion.adicionar_trabajo(nombre_archivo)
        elif opcion == "2":
            cola_impresion.imprimir_trabajo()
        elif opcion == "3":
            cola_impresion.mostrar_trabajos()
        elif opcion == "4":
            if cola_impresion.esta_vacia():
                print("La cola está vacía.")
            elif cola_impresion.esta_llena():
                print("La cola está llena.")
            else:
                print("La cola no está vacía ni llena.")
        elif opcion == "9":
            break
        else:
            print("Opción inválida.")


class ColaCine:
    """Implementa una Cola para el Cine."""

    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.personas = [None] * capacidad
        self.frente = 0
        self.final = -1
        self.tamano = 0

    def vacia(self):
        return self.tamano == 0

    def llena(self):
        return self.tamano == self.capacidad

    def tamanio(self):
        return self.tamano

    def encolar(self, nombre):
        if self.llena():
            print("La cola del cine está llena.")
        else:
            self.final = (self.final + 1) % self.capacidad
            self.personas[self.final] = nombre
            self.tamano += 1

    def desencolar(self):
        if self.vacia():
            print("No hay personas en la cola.")
            return None
        else:
            persona = self.personas[self.frente]
            self.personas[self.frente] = None
            self.frente = (self.frente + 1) % self.capacidad
            self.tamano -= 1
            return persona

    def mostrar(self):
        if self.vacia():
            print("La cola del cine está vacía.")
        else:
            print("Personas en la cola:")
            i = self.frente
            while True:
                print(self.personas[i])
                if i == self.final:
                    break
                i = (i + 1) % self.capacidad

def asignar_asiento(cola, asientos):
    """Asigna un asiento a la siguiente persona en la cola."""

    if cola.vacia():
        print("No hay personas en la cola para asignar asientos.")
        return

    persona = cola.desencolar()
    asiento_asignado = None
    for i in range(len(asientos)):
        for j in range(len(asientos[0])):
            if asientos[i][j] == "":  # Asiento libre
                asientos[i][j] = "Reservado"
                asiento_asignado = (i + 1, j + 1)  # Asientos numerados desde 1
                break
        if asiento_asignado:
            break

    if asiento_asignado:
        print(f"A {persona} se le asignó el asiento: Fila {asiento_asignado[0]}, Columna {asiento_asignado[1]}")
    else:
        print(f"No hay asientos disponibles para {persona}")
        cola.encolar(persona)  # Reinsertar en la cola

def problema14():
    capacidad_cola = int(input("Ingrese la capacidad de la cola del cine: "))
    cola_cine = ColaCine(capacidad_cola)

    # Inicializar matriz de asientos (8x15) con 50 reservados aleatorios
    asientos = [["" for _ in range(15)] for _ in range(8)]
    asientos_reservados = 0
    while asientos_reservados < 50:
        fila = random.randint(0, 7)
        columna = random.randint(0, 14)
        if asientos[fila][columna] == "":
            asientos[fila][columna] = "Reservado"
            asientos_reservados += 1

    while True:
        print("\n--- Cola para Cine ---")
        print("1. Encolar una persona")
        print("2. Desencolar y atender a una persona")
        print("3. Mostrar la cola")
        print("4. Asignar asiento a la siguiente persona")
        print("5. Verificar si la cola está vacía o llena")
        print("6. Salir")
        opcion = input("Ingrese la opción: ")

        if opcion == "1":
            nombre = input("Ingrese el nombre de la persona: ")
            cola_cine.encolar(nombre)
        elif opcion == "2":
            persona_atendida = cola_cine.desencolar()
            if persona_atendida:
                print(f"Atendiendo a: {persona_atendida}")
            else:
                print("No hay personas en la cola.")
        elif opcion == "3":
            cola_cine.mostrar()
        elif opcion == "4":
            asignar_asiento(cola_cine, asientos)
        elif opcion == "5":
            if cola_cine.vacia():
                print("La cola está vacía.")
            elif cola_cine.llena():
                print("La cola está llena.")
            else:
                print(f"La cola tiene {cola_cine.tamano} personas.")
        elif opcion == "6":
            break
        else:
            print("Opción inválida.")

def menu_principal():
    while True:
        print("\n--- Menú Principal ---")
        print("1. Problema 1: Ordenar vector y generar matriz")
        print("2. Problema 2: Matriz de aerolíneas y pasajeros")
        print("3. Problema 3: Ordenar diagonal principal de una matriz")
        print("4. Problema 4: Ordenar cartas con inserción directa")
        print("5. Problema 5: Ordenar estudiantes por código o apellido")
        print("6. Problema 6: Ordenar vector con diferentes métodos")
        print("7. Problema 7: Búsqueda secuencial en una matriz")
        print("8. Problema 8: Búsqueda binaria en un vector ordenado")
        print("9. Problema 9: Generar y manejar NUIPs con pilas")
        print("10. Problema 10: Verificar si una frase es un palíndromo")
        print("11. Problema 11: Manejo de una cola en una ferretería")
        print("12. Problema 12: Lista enlazada de marcas")
        print("13. Problema 13: Cola de impresión")
        print("14. Problema 14: Cola para asignación de asientos en un cine")
        print("0. Salir")

        opcion = input("Ingrese el número del problema que desea ejecutar: ")

        if opcion == "1":
            problema1()
        elif opcion == "2":
            problema2()
        elif opcion == "3":
            problema3()
        elif opcion == "4":
            problema4()
        elif opcion == "5":
            problema5()
        elif opcion == "6":
            problema6()
        elif opcion == "7":
            problema7()
        elif opcion == "8":
            problema8()
        elif opcion == "9":
            problema9()
        elif opcion == "10":
            problema10()
        elif opcion == "11":
            problema11()
        elif opcion == "12":
            problema12()
        elif opcion == "13":
            problema13()
        elif opcion == "14":
            problema14()
        elif opcion == "0":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

# Llamar al menú principal
if __name__ == "__main__":
    menu_principal()
