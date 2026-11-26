from datetime import datetime, timedelta
import openpyxl
# Autor: William Andres Ortiz Estrada. Unilibre cali.
# Lista con los delitos más comunes en Colombia.
delitos_colombia = ["Homicidio", "Robo", "Tráfico de drogas", "Secuestro", "Extorsión", "Fraude",
    "Violación", "Acoso sexual", "Lavado de dinero", "Contrabando", "Terrorismo",
    "Delitos cibernéticos", "Corrupción", "Hurto", "Violencia intrafamiliar",
    "Lesiones personales", "Porte ilegal de armas", "Abuso de autoridad", "Desfalco",
    "Uso indebido de información privilegiada", "Delitos ambientales", "Asociación para delinquir",
    "Delito de lesa humanidad", "Usurpación", "Delito de fuga", "Delito de incendio", "Receptación"]

# Datos usados para fines estadísticos.
cantppl_registrados = 0
cantppl_salida = 0
delitos_frecuentes = []

# Registro de las personas encargadas de los PPL, 1 suboficial y 1 oficial por turno.
registro_encargados = {
    'suboficial': {
        'Rango': [],
        'Placa': [],
        'Nombre': [],
        'Fecha entrada': [],
        'Turno': []
    },
    'oficial': {
        'Rango': [],
        'Placa': [],
        'Nombre': [],
        'Fecha entrada': [],
        'Turno': []
    }
}

# Diccionario donde se van a registrar los PPL mayores de edad.
registro_ppl = {
    'mayor': {
        'Nombre': [],
        'Cedula': [],
        'Fecha de Ingreso': [],
        'Estado de Salud': [],
        'Comportamiento': [],
        'Delito': []
    },
    'menor': {
        'Nombre': [],
        'Tarjeta identidad': [],
        'Fecha de Ingreso': [],
        'Estado de Salud': [],
        'Delito': []
    }
}

#Traslado de PPls cuando alcanza la capacidad maxima el lugar transitorio.
registro_ppl_traslado = {
    'mayor': {
        'Nombre': [],
        'Cedula': [],
        'Fecha de Ingreso': [],
        'Estado de Salud': [],
        'Comportamiento': [],
        'Delito': []
    },
    'menor': {
        'Nombre': [],
        'Tarjeta identidad': [],
        'Fecha de Ingreso': [],
        'Estado de Salud': [],
        'Delito': []
    }
}

# Determina el estado de la infraestructura.
def estado_infraestructura(e_i):
    if e_i == 1:
        print("La infraestructura está en buen estado.\n")
    elif e_i == 2:
        print("La infraestructura necesita algunas reparaciones menores.\n")
    else:
        print("La infraestructura está en mal estado y requiere atención urgente.\n")

def calcular_meses_recluidos(fecha_ingreso):
    fecha_actual = datetime.now()
    meses_recluidos = 0
    
    # Iterar desde la fecha de ingreso hasta la fecha actual
    while fecha_ingreso < fecha_actual:
        # Calcular el próximo mes
        mes_siguiente = fecha_ingreso.month % 12 + 1
        año_siguiente = fecha_ingreso.year if mes_siguiente > 1 else fecha_ingreso.year + 1
        
        # Definir el último día del mes actual
        if mes_siguiente == 2:  # Febrero, considerar años bisiestos
            if (año_siguiente % 4 == 0 and año_siguiente % 100 != 0) or (año_siguiente % 400 == 0):
                dias_mes = 29
            else:
                dias_mes = 28
        elif mes_siguiente in [4, 6, 9, 11]:  # Meses con 30 días
            dias_mes = 30
        else:  # Meses con 31 días
            dias_mes = 31
        
        # Avanzar un mes
        fecha_ingreso += timedelta(days=dias_mes)
        if fecha_ingreso <= fecha_actual:
            meses_recluidos += 1
    
    return meses_recluidos

def reporte_transitorios(registro_ppl):
    if len(registro_ppl['mayor']['Nombre']) == 0:
        print("No hay transitorios en el momento.")
    else:
        print("PPL Mayores de edad:\n")
        for idx, items in enumerate(registro_ppl['mayor']['Nombre'], start=1):
            fecha_ingreso = registro_ppl['mayor']['Fecha de Ingreso'][idx - 1]
            meses_recluido = calcular_meses_recluidos(fecha_ingreso)  # Uso de la nueva función

            print(f"PPL #{idx}\n",
                  f"Cédula de ciudadanía: {registro_ppl['mayor']['Cedula'][idx - 1]}\n",
                  f"Nombres y Apellidos: {items}\n",
                  f"Comportamiento: {'El comportamiento es bueno, puede recibir visita.' if registro_ppl['mayor']['Comportamiento'][idx - 1] else 'El PPL tiene una conducta negativa lo cual deberá ser trasladado.'}\n",
                  f"Salud: {'Su estado de salud está bien.' if registro_ppl['mayor']['Estado de Salud'][idx - 1] else 'Requiere atención médica.'}\n",
                  f"Delito cometido: {registro_ppl['mayor']['Delito'][idx - 1]}\n",
                  f"Fecha de ingreso: {fecha_ingreso.strftime('%d/%m/%Y')}\n",
                  f"Tiempo recluido: {meses_recluido} meses\n")
            
            # Verificación de vencimiento de términos
            if meses_recluido >= 8:
                print("Aviso: El PPL está próximo a vencimiento de términos acorde a la ley 906.\n")

        print("\nPPL Menores de edad:\n")
        for idx, items in enumerate(registro_ppl['menor']['Nombre'], start=1):
            print(f"PPL #{idx}\n",
                  f"Tarjeta de identidad: {registro_ppl['menor']['Tarjeta identidad'][idx - 1]}\n",
                  f"Nombres y Apellidos: {items}\n",
                  f"Salud: {'Su estado de salud está bien.' if registro_ppl['menor']['Estado de Salud'][idx - 1] else 'Requiere atención médica.'}\n",
                  f"Delito cometido: {registro_ppl['menor']['Delito'][idx - 1]}\n")
        
        print("Los menores de edad se pondran a disposicion de infancia y adolescencia para reestablecer sus derechos acorde a la ley 1098 de 2006, ya que estos no pueden permanecer dentro de un lugar transitorio con mayores de edad.")
    
    print("Personas privadas de la libertad que van de traslado ya que la estacion de policia excedio el cupo de almacenamiento: ")
    if len(registro_ppl_traslado['mayor']['Nombre']) == 0:
        print("No hay transitorios en el momento.")
    else:
        print("PPL Mayores de edad:\n")
        for idx, items in enumerate(registro_ppl_traslado['mayor']['Nombre'], start=1):
            fecha_ingreso = registro_ppl_traslado['mayor']['Fecha de Ingreso'][idx - 1]
            meses_recluido = calcular_meses_recluidos(fecha_ingreso)  # Uso de la nueva función

            print(f"PPL #{idx}\n",
                  f"Cédula de ciudadanía: {registro_ppl_traslado['mayor']['Cedula'][idx - 1]}\n",
                  f"Nombres y Apellidos: {items}\n",
                  f"Comportamiento: {'El comportamiento es bueno, puede recibir visita.' if registro_ppl_traslado['mayor']['Comportamiento'][idx - 1] else 'El PPL tiene una conducta negativa lo cual deberá ser trasladado.'}\n",
                  f"Salud: {'Su estado de salud está bien.' if registro_ppl_traslado['mayor']['Estado de Salud'][idx - 1] else 'Requiere atención médica.'}\n",
                  f"Delito cometido: {registro_ppl_traslado['mayor']['Delito'][idx - 1]}\n",
                  f"Fecha de ingreso: {fecha_ingreso.strftime('%d/%m/%Y')}\n",
                  f"Tiempo recluido: {meses_recluido} meses\n")
            
            # Verificación de vencimiento de términos
            if meses_recluido >= 8:
                print("Aviso: El PPL está próximo a vencimiento de términos acorde a la ley 906.\n")

        print("\nPPL Menores de edad:\n")
        for idx, items in enumerate(registro_ppl['menor']['Nombre'], start=1):
            print(f"PPL #{idx}\n",
                  f"Tarjeta de identidad: {registro_ppl_traslado['menor']['Tarjeta identidad'][idx - 1]}\n",
                  f"Nombres y Apellidos: {items}\n",
                  f"Salud: {'Su estado de salud está bien.' if registro_ppl['menor']['Estado de Salud'][idx - 1] else 'Requiere atención médica.'}\n",
                  f"Delito cometido: {registro_ppl_traslado['menor']['Delito'][idx - 1]}\n")
#Funcion que va registrar el delito cometido por cada ppl y se va almacenar tambien en una variable que va ser las estadisticas de delitos mas comunes cometidos.
def delitos():
    global delitos_colombia, delitos_frecuentes

    for index, delito in enumerate(delitos_colombia, start=1):
        print(f"{index}.{delito}.\n")
    seleccionar = int(input("Digite el número del delito a registrar: "))
    delitos_frecuentes.append(delitos_colombia[seleccionar - 1])

    return delitos_colombia[seleccionar - 1]

# Función para registrar PPL.
def registros_ppl(capacidad_maxima):
    global cantppl_registrados, registro_ppl, registro_ppl_traslado

    cant_ppl = int(input("¿Cuántos PPL va a registrar?: "))

    # Registrar PPL dentro de la capacidad máxima.
    for _ in range(min(cant_ppl, capacidad_maxima)):
        nombre = input("Nombres y Apellidos: ")
        identificacion = int(input("Digite la cédula o la tarjeta de identidad del PPL: "))
        fecha_ingreso = datetime.now()  # Captura la fecha y hora actuales.
        estado_salud = int(input("Estado de salud (1 = Bien, 0 = Requiere atención médica): "))
        comportamiento = int(input("Digite el comportamiento: 1. Bueno, 2. Malo: "))
        tipo_delito = delitos()
        preguntar_edad = int(input("¿La persona que va a registrar es mayor de edad? 1. Sí, 2. No: "))
        
        if preguntar_edad != 1:
            registro_ppl['menor']['Nombre'].append(nombre)
            registro_ppl['menor']['Tarjeta identidad'].append(identificacion)
            registro_ppl['menor']['Fecha de Ingreso'].append(fecha_ingreso)
            registro_ppl['menor']['Estado de Salud'].append(estado_salud)
            registro_ppl['menor']['Delito'].append(tipo_delito)
        else:
            registro_ppl['mayor']['Nombre'].append(nombre)
            registro_ppl['mayor']['Cedula'].append(identificacion)
            registro_ppl['mayor']['Fecha de Ingreso'].append(fecha_ingreso)
            registro_ppl['mayor']['Estado de Salud'].append(estado_salud)
            registro_ppl['mayor']['Comportamiento'].append(comportamiento)
            registro_ppl['mayor']['Delito'].append(tipo_delito)

        cantppl_registrados += 1  # Incrementa el contador total de PPLs registrados.

    # Si se excede la capacidad, registrar los que faltan en el traslado.
    if cant_ppl > capacidad_maxima:
        print("Se ha excedido la capacidad máxima de almacenamiento de PPLs. Los próximos a registrar serán trasladados a otros lugares transitorios.\n")
        for _ in range(cant_ppl - capacidad_maxima):
            nombre = input("Nombres y Apellidos: ")
            identificacion = int(input("Digite la cédula o la tarjeta de identidad del PPL: "))
            fecha_ingreso = datetime.now()  # Captura la fecha y hora actuales.
            estado_salud = int(input("Estado de salud (1 = Bien, 0 = Requiere atención médica): "))
            comportamiento = int(input("Digite el comportamiento: 1. Bueno, 2. Malo: "))
            tipo_delito = delitos()
            preguntar_edad = int(input("¿La persona que va a registrar es mayor de edad? 1. Sí, 2. No: "))
        
            if preguntar_edad != 1:
                registro_ppl_traslado['menor']['Nombre'].append(nombre)
                registro_ppl_traslado['menor']['Tarjeta identidad'].append(identificacion)
                registro_ppl_traslado['menor']['Fecha de Ingreso'].append(fecha_ingreso)
                registro_ppl_traslado['menor']['Estado de Salud'].append(estado_salud)
                registro_ppl_traslado['menor']['Delito'].append(tipo_delito)
            else:
                registro_ppl_traslado['mayor']['Nombre'].append(nombre)
                registro_ppl_traslado['mayor']['Cedula'].append(identificacion)
                registro_ppl_traslado['mayor']['Fecha de Ingreso'].append(fecha_ingreso)
                registro_ppl_traslado['mayor']['Estado de Salud'].append(estado_salud)
                registro_ppl_traslado['mayor']['Comportamiento'].append(comportamiento)
                registro_ppl_traslado['mayor']['Delito'].append(tipo_delito)

            cantppl_registrados += 1  # Incrementa el contador total de PPLs registrados.

    print("Se ha registrado con éxito.\n")
# Función para determinar el turno basado en la hora actual
def determinar_turno():
    hora_actual = datetime.now().hour

    if 21 <= hora_actual < 6:
        return "Primer turno."
    elif 6 <= hora_actual < 13:
        return "Segundo turno."
    elif 13 <= hora_actual < 21:
        return "Tercer turno."

def determinar_rango(rango):
    #Listas con los rangos del nivel ejecutivo y directivo de la policia nacional de colombia.
    #NiVEL EJECUTIVO
    #PP = Patrullero de policia, PT = Patrullero, SI = Subintendente, IT = Intendente, IJ = Intendente Jefe, SC = Subcomisario, CM = Comisario.
    #NIVEL DIRECTIVO
    #ST = Subteniente, TE = Teniente, CT = Capitan, MY = Mayor, TC = Teniente Coronel, CR = Coronel, BG = Brigadier General, MY = Mayor General. GR = General. 
    
    grados_suboficial = ["PP","PT","SI","IT","IJ","SC","CM"]
    grados_oficial = ["ST","TE","CT","MY","TC","CR","BG","MG","GR"]
    if rango == 'suboficial':
        for idx, sub in enumerate(grados_suboficial, start=1):
            print(f"{idx}.{sub}")
        
        select = int(input("Digite el numero de su rango: ")) 
        return grados_suboficial[select-1]
        
    elif rango == 'oficial':
        for idx, ofi in enumerate(grados_oficial, start=1):
            print(f"{idx}.{ofi}")

        select = int(input("Digite el numero de su rango: ")) 
        return grados_oficial[select-1] 

def registrar_datos_encargados(rango):
    rango_seleccionado = determinar_rango(rango)
    placa = int(input("Placa: "))
    nombre = input("Nombres y Apellidos: ")
    turno = determinar_turno()  # Determinar el turno automáticamente
    hora_ingreso = datetime.now()

    if rango == 'suboficial':
        registro_encargados['suboficial']['Rango'].append(rango_seleccionado)
        registro_encargados['suboficial']['Placa'].append(placa)
        registro_encargados['suboficial']['Nombre'].append(nombre)
        registro_encargados['suboficial']['Fecha entrada'].append(hora_ingreso)
        registro_encargados['suboficial']['Turno'].append(turno)

    elif rango == 'oficial':
        registro_encargados['oficial']['Rango'].append(rango_seleccionado)
        registro_encargados['oficial']['Placa'].append(placa)
        registro_encargados['oficial']['Nombre'].append(nombre)
        registro_encargados['oficial']['Fecha entrada'].append(hora_ingreso)
        registro_encargados['oficial']['Turno'].append(turno)

def guardar_datos(delitos_frecuentes, registro_ppl, registro_encargados, cantppl_registrados, registro_ppl_traslado):
    # Cargar el archivo de Excel existente
    workbook = openpyxl.load_workbook("GestorPPL.xlsx")

    # Seleccionar la hoja específica donde deseas agregar los nombres
    hoja = workbook["Minuta"]  # Cambia "Minuta" por el nombre de tu hoja si es diferente
    hoja2 = workbook["Registro_PPL_mayores"]
    hoja3 = workbook["Registro_PPL_menores"]
    hoja4 = workbook["Estadistica"]
    hoja5 = workbook["PPL_traslado"]
    print("Registros de suboficiales y oficiales: \n")

    if len(registro_encargados['suboficial']['Nombre']) !=0 and len(registro_encargados['oficial']['Nombre']) !=0:
        # Unificar celdas (merge cells) para los oficiales
        for i in range(len(registro_encargados['oficial']['Nombre'])):
            hoja.merge_cells(start_row=i + 5, start_column=3, end_row=i + 5, end_column=4)  # C=3, D=4

        # Agregar datos de oficiales a la hoja de Excel
        fila_oficial = 5  # Comenzar a partir de la fila 5
        for i in range(len(registro_encargados['oficial']['Nombre'])):
            print(f"Oficial: {i + 1}")
            hoja[f'A{fila_oficial}'] = registro_encargados['oficial']['Rango'][i]
            hoja[f'B{fila_oficial}'] = registro_encargados['oficial']['Placa'][i]
            hoja[f'C{fila_oficial}'] = registro_encargados['oficial']['Nombre'][i]
            hoja[f'E{fila_oficial}'] = registro_encargados['oficial']['Fecha entrada'][i]
            hoja[f'F{fila_oficial}'] = registro_encargados['oficial']['Turno'][i]
            fila_oficial += 1  # Incrementar el índice de fila para el siguiente oficial

        # Unificar celdas (merge cells) para los suboficiales
        for i in range(len(registro_encargados['suboficial']['Nombre'])):
            hoja.merge_cells(start_row=fila_oficial + i, start_column=3, end_row=fila_oficial + i, end_column=4)  # C=3, D=4

        # Agregar datos de suboficiales a la hoja de Excel
        fila_suboficial = fila_oficial  # Comenzar a partir de la última fila ocupada
        for i in range(len(registro_encargados['suboficial']['Nombre'])):
            print(f"Suboficial: {i + 1}")
            hoja[f'A{fila_suboficial}'] = registro_encargados['suboficial']['Rango'][i]
            hoja[f'B{fila_suboficial}'] = registro_encargados['suboficial']['Placa'][i]
            hoja[f'C{fila_suboficial}'] = registro_encargados['suboficial']['Nombre'][i]
            hoja[f'E{fila_suboficial}'] = registro_encargados['suboficial']['Fecha entrada'][i]
            hoja[f'F{fila_suboficial}'] = registro_encargados['suboficial']['Turno'][i]
            fila_suboficial += 1  # Incrementar el índice de fila para el siguiente suboficial
    else:
        print("No hay encargados para registrar.")

    #Registro PPL mayores de edad.
    if len(registro_ppl['mayor']['Nombre']) != 0:
        print("Registros de PPLs mayores de edad: \n")
        # El max_length_ppl evalúa la longitud máxima de las dos claves de mayor y menor
       
        # Unificar celdas (merge cells):
        for i in range(len(registro_ppl['mayor']['Nombre'])):
            hoja2.merge_cells(start_row=i+5, start_column=2, end_row=i+5, end_column=3)  # B=2,C=3
       
        # Agregar datos a la hoja de PPLS MAYORES de edad.
        for i in range(len(registro_ppl['mayor']['Nombre'])):
            print(f"PPL: {i+1}")
            hoja2[f'A{i+5}'] = registro_ppl['mayor']['Cedula'][i]
            hoja2[f'B{i+5}'] = registro_ppl['mayor']['Nombre'][i]
            hoja2[f'D{i+5}'] = registro_ppl['mayor']['Fecha de Ingreso'][i]
            hoja2[f'E{i+5}'] = registro_ppl['mayor']['Comportamiento'][i]
            hoja2[f'F{i+5}'] = registro_ppl['mayor']['Estado de Salud'][i]
            hoja2[f'G{i+5}'] = registro_ppl['mayor']['Delito'][i]
    else:
        print("No hay PPls mayores de edad para registrar.")

    #Registro PPL menores de edad.
    if len(registro_ppl['menor']['Nombre']) != 0:
        for i in range(len(registro_ppl['menor']['Nombre'])):
            hoja3.merge_cells(start_row=i+5, start_column=2, end_row=i+5, end_column=3)  # B=2,C=3
        
        for i in range(len(registro_ppl['menor']['Nombre'])):
            print(f"PPL: {i+1}")
            hoja3[f'A{i+5}'] = registro_ppl['menor']['Tarjeta identidad'][i]
            hoja3[f'B{i+5}'] = registro_ppl['menor']['Nombre'][i]
            hoja3[f'D{i+5}'] = registro_ppl['menor']['Fecha de Ingreso'][i]
            hoja3[f'E{i+5}'] = registro_ppl['menor']['Estado de Salud'][i]
            hoja3[f'F{i+5}'] = registro_ppl['menor']['Delito'][i]
        
    else:
        print("No hay PPLs menores de edad para registrar.")

    #Registro PPLs para traslado.
    if len(registro_ppl_traslado['menor']['Nombre']) !=0 and len(registro_ppl_traslado['mayor']['Nombre']) !=0:
        # El max_length_encargados evalúa la longitud máxima de las dos claves de menor y mayor.
        max_length_ppl_traslado = max(len(registro_ppl_traslado['menor']['Nombre']), len(registro_ppl_traslado['mayor']['Nombre']))

        # Unificar celdas (merge cells):
        for i in range(max_length_ppl_traslado):
            hoja5.merge_cells(start_row=i+5, start_column=2, end_row=i+5, end_column=3)  # B=2, C=3

        # Agregar datos a minuta
        for i in range(max_length_ppl_traslado):
            if i < len(registro_ppl_traslado['mayor']['Nombre']):
                print(f"PPL Mayor de edad: {i+1}")
                hoja5[f'A{i+5}'] = registro_ppl_traslado['mayor']['Cedula'][i]
                hoja5[f'B{i+5}'] = registro_ppl_traslado['mayor']['Nombre'][i]
                hoja5[f'D{i+5}'] = registro_ppl_traslado['mayor']['Fecha de Ingreso'][i]
                hoja5[f'E{i+5}'] = registro_ppl_traslado['mayor']['Comportamiento'][i]
                hoja5[f'F{i+5}'] = registro_ppl_traslado['mayor']['Estado de Salud'][i]
                hoja5[f'G{i+5}'] = registro_ppl_traslado['mayor']['Delito'][i]

            if i < len(registro_ppl_traslado['menor']['Nombre']):
                print(f"PPL menor de edad: {i+1}")
                hoja5[f'A{i+5}'] = registro_ppl_traslado['menor']['Tarjeta identidad'][i]
                hoja5[f'B{i+5}'] = registro_ppl_traslado['menor']['Nombre'][i]
                hoja5[f'D{i+5}'] = registro_ppl_traslado['menor']['Fecha de Ingreso'][i]
                hoja5[f'E{i+5}'] = registro_ppl_traslado['menor']['Estado de Salud'][i]
                hoja5[f'F{i+5}'] = registro_ppl_traslado['menor']['Delito'][i]
    else:
        print("No hay ppls de traslado para para registrar.")

    if len(delitos_frecuentes) != 0:
        from collections import Counter
        #Diccionario nuevo que almacena como clave el nombre del delito y el valor las veces que se ha cometido
        frecuencia_delitos = Counter(delitos_frecuentes)
        for idx, (delito, frecuencia) in enumerate(frecuencia_delitos.items(), start=0):
            hoja4[f'A{idx+5}'] = delito            # Columna A: nombre del delito (clave)
            hoja4[f'B{idx+5}'] = frecuencia        # Columna B: frecuencia del delito (valor)
        
        hoja4[f'C5'] = cantppl_registrados
    else:
        print("No hay delitos para registrar.")

    # Guardar los cambios en el archivo de Excel
    workbook.save("GestorPPL.xlsx")
    print("Los registros se han guardado correctamente en 'GestorPPL.xlsx'.")

def registro_encargados_ppl():
    #Esto permite que no se registren mas de dos encargados de los ppl en un mismo turno
    suboficial_registrado = False
    oficial_registrado = False

    while not (suboficial_registrado and oficial_registrado):
        preguntar_rango = int(input("¿Quién se registra? 1. Suboficial, 2. Oficial: "))
        if preguntar_rango == 1 and not suboficial_registrado:
            registrar_datos_encargados('suboficial')
            suboficial_registrado = True
        elif preguntar_rango == 2 and not oficial_registrado:
            registrar_datos_encargados('oficial')
            oficial_registrado = True
        elif suboficial_registrado:
            print("Ya se ha registrado un suboficial. No se puede registrar otro.\n")
        elif oficial_registrado:
            print("Ya se ha registrado un oficial. No se puede registrar otro.\n")
            
#Reporte general.
def reporte_general(e_i):
    global delitos_frecuentes, registro_ppl,registro_encargados, registro_ppl_traslado, cantppl_registrados
    estado_infraestructura(e_i)
    reporte_transitorios(registro_ppl) 

    print("PPLs que no pueden estar en la estacion de policia debido a que excede la capacidad maxima de almacenamiento.\n")
    print(f"PPls pendientes por trasladar: {len(registro_ppl_traslado['mayor']['Nombre']) + len(registro_ppl_traslado['menor']['Nombre'])}\n")

    from collections import Counter
    conteo = Counter(delitos_frecuentes)
    print("\nConteo de delitos más frecuentes:", f"{conteo}")
    
def inicio():
    # Capacidad máxima de un lugar transitorio.
    capacidad_maxima = int(input("Capacidad máxima del lugar transitorio: "))
    e_i = int(input("Ingrese un número acorde al estado de la infraestructura: 1. Bueno, 2. Regular, 3. Malo: "))
    
    #Primero llamamos la funcion de los encargados de los ppl para poder iniciar con el resto de funciones, sin una persona a cargo no se puede hacer nada.
    registro_encargados_ppl()
   
    # Diccionario para hacer el "switch-case", esto con el fin de no usar condicionales anidados
    #lambda se usa para crear variables temporales asi el tiempo de ejecucion del algoritmo es mas eficiente.
    opciones = {
        1: lambda: registros_ppl(capacidad_maxima),
        2: lambda: estado_infraestructura(e_i),
        3: lambda: reporte_general(e_i),
        4: lambda: guardar_datos(delitos_frecuentes, registro_ppl, registro_encargados, cantppl_registrados, registro_ppl_traslado),
        5: lambda:exit("Saliendo del programa...")
    }
    
    while True:

        print("\nMANEJO DE LOS PPL E INFRAESTRUCTURA DENTRO DE UNA ESTACION DE POLICIA.")
        print("----------------------------------------------")
        print("1. Registrar PPL.")
        print("2. Generar reporte estado de infraestructura.")
        print("3. Generar reporte de PPL registrados.")
        print("4. Guardar datos en excel.")
        print("5. Salir")
        
        try:
            opcion = int(input("Digite una opción: "))
            if opcion in opciones:
                opciones[opcion]()
            else:
                print("Digite una opción válida.")
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número.")
inicio()
