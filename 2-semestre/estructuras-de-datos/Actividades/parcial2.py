import random

def asignar_turno(cola_pacientes_prioritarios, cola_pacientes_regulares):
    # Asignar turnos a pacientes
    # Se asignan turnos a pacientes prioritarios y regulares
    # Se generan cedulas aleatorias y se asignan turnos
    # Se asigna un turno a cada paciente
    # Se asigna un tipo de paciente (1 = prioritario, 2 = regular)
    # Se asigna un turno a cada paciente
    # Verificamos primero si ya se ha invocado la funcion, en caso tal, se borra la anterior cola de pacientes.

    if len(cola_pacientes_prioritarios) > 0 and len(cola_pacientes_regulares) > 0:
        print("Ya se han asignado turnos a los pacientes. Se reiniciara la cola de pacientes.")
        cola_pacientes_prioritarios = []
        cola_pacientes_regulares = []

    n = int(input("¿Cuantas cedulas desea ingresar? "))
    for i in range(n):
        cedula = random.randint(10000000, 99999999)
        tipo_paciente = random.randint(1, 2)
        turno = i + 1
        paciente  = [cedula, tipo_paciente, turno]
        # Se asigna un tipo de paciente (1 = prioritario, 2 = regular)
        if tipo_paciente == 1:
            cola_pacientes_prioritarios.append(paciente)
        else:
            cola_pacientes_regulares.append(paciente)
            
    print("Se asignaron turnos a los pacientes.")

    print("Pacientes prioritarios:")
    for paciente in cola_pacientes_prioritarios:
        print(f"Cedula: {paciente[0]}, Tipo: {paciente[1]}, Turno: {paciente[2]}")

    print("Pacientes regulares:")
    for paciente in cola_pacientes_regulares:
        print(f"Cedula: {paciente[0]}, Tipo: {paciente[1]}, Turno: {paciente[2]}")

    return cola_pacientes_prioritarios, cola_pacientes_regulares
    
def atencion_y_reporte(cola_pacientes_prioritarios, cola_pacientes_regulares):
    # Ver pacientes en cola

    if len(cola_pacientes_prioritarios) == 0 and len(cola_pacientes_regulares) == 0:
        print("No hay pacientes en cola.")
        return cola_pacientes_prioritarios, cola_pacientes_regulares
    
    else:
        if len(cola_pacientes_prioritarios) > 0:
            atendido = cola_pacientes_prioritarios.pop(0)
            print(f"Se atendio al paciente prioritario con cedula: {atendido[0]} y turno: {atendido[2]}.")
        else:
            print("No hay pacientes prioritarios en cola.")
        
        if len(cola_pacientes_regulares) > 0:
            atendido = cola_pacientes_regulares.pop(0)
            print(f"Se atendio al paciente regular con cedula: {atendido[0]} y turno: {atendido[2]}.")
        else:
            print("No hay pacientes regulares en cola.")
        
    print("Pacientes prioritarios restantes:")
    if len(cola_pacientes_prioritarios) > 0:
        for paciente in cola_pacientes_prioritarios:
            print(f"Cedula: {paciente[0]}, Turno: {paciente[2]}")
    else:
        print("No hay pacientes prioritarios en cola.")
    
    print("Pacientes regulares restantes:")
    if len(cola_pacientes_prioritarios) > 0:
        for paciente in cola_pacientes_prioritarios:
            print(f"Cedula: {paciente[0]}, Tipo: {paciente[1]}, Turno: {paciente[2]}")
    else:
        print("No hay pacientes prioritarios en cola.")
    

    return cola_pacientes_prioritarios, cola_pacientes_regulares

    
def ordenar_pacientes(cola_pacientes_prioritarios, cola_pacientes_regulares):
    # Ordenar pacientes por cedula
    resultante = []
    #Verificamos si hay pacientes en cola, en caso tal, se ordenan por cedula.
    if len(cola_pacientes_prioritarios) == 0 and len(cola_pacientes_regulares) == 0:
        print("No hay pacientes en cola.")
        return cola_pacientes_prioritarios, cola_pacientes_regulares
    
    else:

        resultante+=cola_pacientes_prioritarios+cola_pacientes_regulares
        n = len(resultante)
        comparaciones = 0
        #Ordenamos la lista de pacientes por cedula, utilizando el algoritmo de ordenamiento por insercion.
        for i in range(1,n):       
            clave = resultante[i]
            j = i - 1
            while j >= 0 and clave < resultante[j]:
                resultante[j + 1] = resultante[j]
                j -= 1
                comparaciones += 1
            resultante[j + 1] = clave
            comparaciones += 1
        #Imprimimos la lista de pacientes ordenados por cedula. 
        print("Pacientes ordenados por cedula:")
        for paciente in resultante:
            print(f"Cedula: {paciente[0]}, Tipo: {paciente[1]}, Turno: {paciente[2]}")
        
        print(f"Se realizaron {comparaciones} comparaciones.")
        return resultante


def buscar_paciente(lista, objetivo):
    print("Buscando pacientes por cedula.")
    # Buscamos pacientes por cedula
    izquierda, derecha = 0, len(lista) - 1
    comparaciones = 0
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        comparaciones += 1
        # Verificamos si el paciente se encuentra en la lista
        if lista[medio] == objetivo:
            print(f"\nPaciente encontrado en la fila {medio + 1} (índice {medio}).")
            print(f"Cédula: {lista[medio][0]}, Tipo: {lista[medio][1]}, Turno: {lista[medio][2]}.")
            print(f"Se requirieron {comparaciones} comparaciones.")
            return True
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1

    print(f"\nNo se encontró ningún paciente con la cédula {objetivo}.")
    print(f"Se requirieron {comparaciones} comparaciones.")
    return False  # Devuelve -1 si no se encuentra el objetivo


def main():
    #Menu para la gestion de usuarios de una EPS    
    cola_pacientes_prioritarios = []
    cola_pacientes_regulares = []
    pacientes_ordenados = []
    while True:
        print("Menu de opciones:")
        print("1. Asignacion de turnos a pacientes.")
        print("2. Atencion y reporte de pacientes.")
        print("3. Ordenar pacientes a atender por cedula.")
        print("4. Busqueda de pacientes por cedula.")
        print("5. Salir.")
        opcion = int(input("Seleccione una opcion: "))
        
        match opcion:

            case 1:
                cola_pacientes_prioritarios, cola_pacientes_regulares = asignar_turno(cola_pacientes_prioritarios, cola_pacientes_regulares)

            case 2:
                cola_pacientes_prioritarios, cola_pacientes_regulares = atencion_y_reporte(cola_pacientes_prioritarios, cola_pacientes_regulares)

            case 3:
                pacientes_ordenados = ordenar_pacientes(cola_pacientes_prioritarios, cola_pacientes_regulares)

            case 4:
                cedula_buscar = int(input("Ingrese la cedula del paciente a buscar: "))
                # Buscamos el paciente en la lista de pacientes ordenados
                if len(pacientes_ordenados) > 0:
                    buscar_paciente(pacientes_ordenados, cedula_buscar)
                else:
                    print("No hay pacientes en la lista ordenada. Primero debe ordenar los pacientes (opcion 3).")

            case 5:

                exit("Saliendo del programa.")
                break
            case _:
                # Si la opcion no es valida, se imprime un mensaje de error y se vuelve a mostrar el menu.
                print("Opcion no valida. Intente de nuevo.")
                continue

main()