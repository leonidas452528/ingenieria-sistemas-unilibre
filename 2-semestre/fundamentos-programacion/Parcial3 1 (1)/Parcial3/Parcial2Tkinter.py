import tkinter as tk
from tkinter import Entry, Button, Label, StringVar, Toplevel,ttk,messagebox, DISABLED
from datetime import datetime
import openpyxl
import os
from collections import Counter

# Lista de delitos
delitos_colombia = [
    "Homicidio", "Robo", "Tráfico de drogas", "Secuestro", "Extorsión", "Fraude",
    "Violación", "Acoso sexual", "Lavado de dinero", "Contrabando", "Terrorismo",
    "Delitos cibernéticos", "Corrupción", "Hurto", "Violencia intrafamiliar",
    "Lesiones personales", "Porte ilegal de armas", "Abuso de autoridad", "Desfalco",
    "Uso indebido de información privilegiada", "Delitos ambientales", "Asociación para delinquir",
    "Delito de lesa humanidad", "Usurpación", "Delito de fuga", "Delito de incendio", "Receptación"
]

# Datos usados para fines estadísticos.
cantppl_registrados = 0
delitos_frecuentes = []

# Diccionarios para registrar PPLs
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
capacidad_ppls = 0

if not os.path.exists("GestorPPL.xlsx"):
    # Crear el archivo y las hojas necesarias
    workbook = openpyxl.Workbook()
    # Aquí puedes crear las hojas y configuraciones necesarias
else:
    workbook = openpyxl.load_workbook("GestorPPL.xlsx")

def determinar_turno():
    hora_actual = datetime.now().hour

    if 21 <= hora_actual < 6:
        return "Primer turno."
    elif 6 <= hora_actual < 13:
        return "Segundo turno."
    elif 13 <= hora_actual < 21:
        return "Tercer turno."
    
def mostrar_ventana_suboficial():
    #Abre una nueva ventana
    ventana_suboficial = Toplevel(root)
    ventana_suboficial.geometry("600x400")
    ventana_suboficial.title("Registrar Suboficial")
    #Datos fecha actual
    Label(ventana_suboficial, text="Registro de Suboficial").pack()
    Label(ventana_suboficial, text="Fecha de Entrada:").pack()
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    Label(ventana_suboficial, text=fecha_actual).pack()
    #Llamar funcion para determinar el turno en el que se registra
    turno_actual = determinar_turno()
    Label(ventana_suboficial, text="Turno:").pack()
    Label(ventana_suboficial, text=turno_actual).pack()

    #Selecciona el rango
    Label(ventana_suboficial, text="Rango:").pack()
    rango_var = StringVar()
    rango_combobox = ttk.Combobox(ventana_suboficial, textvariable=rango_var)
    rango_combobox['values'] = ("PP","PT","SI","IT","IJ","SC","CM")
    rango_combobox.pack()

    #Digita el numero de placa
    Label(ventana_suboficial, text="Placa:").pack()
    placa_entry = Entry(ventana_suboficial)
    placa_entry.pack()

    #Nombres y apellidos del suboficial encargado
    Label(ventana_suboficial, text="Nombres y Apellidos:").pack()
    nombre_entry = Entry(ventana_suboficial)
    nombre_entry.pack()
    # Validar que todos los campos estén diligenciados
    if not rango_var or not placa_entry or not nombre_entry:
        messagebox.showwarning("Campos incompletos", "Por favor, complete todos los campos.")
        return
    #Guardamos los datos en una lista de suboficiales
    def registrar_suboficial():
        rango = rango_var.get()
        placa = placa_entry.get()
        nombre = nombre_entry.get()
        registrar_datos_encargados_suboficial(rango,placa, nombre, fecha_actual, turno_actual)
        ventana_suboficial.destroy()
        mostrar_ventana_oficial()  # Abre ventana para registrar oficial

    Button(ventana_suboficial, text="Registrar Suboficial", command=registrar_suboficial).pack()

def registrar_datos_encargados_suboficial(rango,placa, nombre, fecha_entrada, turno):
    registro_encargados['suboficial']['Rango'].append(rango)
    registro_encargados['suboficial']['Placa'].append(placa)
    registro_encargados['suboficial']['Nombre'].append(nombre)
    registro_encargados['suboficial']['Fecha entrada'].append(fecha_entrada)
    registro_encargados['suboficial']['Turno'].append(turno)
    # Desactiva botón de registrar suboficial
    btn_registrar_suboficial.config(state=DISABLED)

def mostrar_ventana_oficial():
    ventana_oficial = Toplevel(root)
    ventana_oficial.geometry("600x400")
    ventana_oficial.title("Registrar Oficial")

    Label(ventana_oficial, text="Registro de Oficial").pack()
    Label(ventana_oficial, text="Fecha de Entrada:").pack()
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    Label(ventana_oficial, text=fecha_actual).pack()

    turno_actual = determinar_turno()
    Label(ventana_oficial, text="Turno:").pack()
    Label(ventana_oficial, text=turno_actual).pack()

     #Selecciona el rango
    Label(ventana_oficial, text="Rango:").pack()
    rango_var = StringVar()
    rango_combobox = ttk.Combobox(ventana_oficial, textvariable=rango_var)
    rango_combobox['values'] = ("ST","TE","CT","MY","TC","CR","BG","MG","GN")
    rango_combobox.pack()

    Label(ventana_oficial, text="Placa:").pack()
    placa_entry = Entry(ventana_oficial)
    placa_entry.pack()

    Label(ventana_oficial, text="Nombres y Apellidos:").pack()
    nombre_entry = Entry(ventana_oficial)
    nombre_entry.pack()

    Label(ventana_oficial, text="Capacidad Máxima de PPLs:").pack()
    capacidad_entry = Entry(ventana_oficial)
    capacidad_entry.pack()

    Label(ventana_oficial, text="Estado de la Infraestructura:").pack()
    estado_var = StringVar()
    estado_combobox = ttk.Combobox(ventana_oficial, textvariable=estado_var)
    estado_combobox['values'] = ("Bueno", "Regular", "Malo")
    estado_combobox.pack()

    # Validar que todos los campos estén diligenciados
    if not rango_var or not placa_entry or not nombre_entry or not capacidad_entry or not estado_var:
        messagebox.showwarning("Campos incompletos", "Por favor, complete todos los campos.")
        return
    
    def registrar_oficial():
        rango = rango_var.get()
        placa = placa_entry.get()
        nombre = nombre_entry.get()
        capacidad_maxima = capacidad_entry.get()
        estado_infraestructura = estado_var.get()
        registrar_datos_encargados_oficial(rango,placa, nombre, fecha_actual, turno_actual, capacidad_maxima, estado_infraestructura)
        ventana_oficial.destroy()
    
        
    Button(ventana_oficial, text="Registrar Oficial", command=registrar_oficial).pack()

def registrar_datos_encargados_oficial(rango,placa, nombre, fecha_entrada, turno, capacidad_maxima, estado_infraestructura):
    registro_encargados['oficial']['Rango'].append(rango)
    registro_encargados['oficial']['Placa'].append(placa)
    registro_encargados['oficial']['Nombre'].append(nombre)
    registro_encargados['oficial']['Fecha entrada'].append(fecha_entrada)
    registro_encargados['oficial']['Turno'].append(turno)
    # Guardar capacidad máxima y estado de infraestructura en variables globales o en un diccionario
    global capacidad_ppls, estado_infra
    capacidad_ppls = int(capacidad_maxima)
    estado_infra = estado_infraestructura
    # Desactiva botón de registrar oficial
    btn_registrar_oficial.config(state=DISABLED)

# Función para registrar PPL
def abrir_registro_ppl(capacidad_maxima):
    def registrar_ppl():
        global cantppl_registrados

        nombre = entry_nombre.get()
        identificacion = entry_identificacion.get()
        fecha_ingreso = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        estado_salud = combobox_estado_salud.get()
        comportamiento = combobox_comportamiento.get()
        tipo_delito = combobox_delito.get()
        preguntar_edad = combobox_edad.get()

        # Validar que todos los campos estén diligenciados
        if not nombre or not identificacion or not estado_salud or not comportamiento or not tipo_delito or not preguntar_edad:
            messagebox.showwarning("Campos incompletos", "Por favor, complete todos los campos.")
            return
        
        if preguntar_edad == "No":
            if cantppl_registrados < capacidad_maxima:
                registro_ppl['menor']['Nombre'].append(nombre)
                registro_ppl['menor']['Tarjeta identidad'].append(identificacion)
                registro_ppl['menor']['Fecha de Ingreso'].append(fecha_ingreso)
                registro_ppl['menor']['Estado de Salud'].append(estado_salud)
                registro_ppl['menor']['Delito'].append(tipo_delito)
            else:
                messagebox.showwarning("Aviso","Sera trasladado ya que se excedio el limite de capacidad en la estacion.")
                registro_ppl_traslado['menor']['Nombre'].append(nombre)
                registro_ppl_traslado['menor']['Tarjeta identidad'].append(identificacion)
                registro_ppl_traslado['menor']['Fecha de Ingreso'].append(fecha_ingreso)
                registro_ppl_traslado['menor']['Estado de Salud'].append(estado_salud)
                registro_ppl_traslado['menor']['Delito'].append(tipo_delito)
        else:
            if cantppl_registrados < capacidad_maxima:
                registro_ppl['mayor']['Nombre'].append(nombre)
                registro_ppl['mayor']['Cedula'].append(identificacion)
                registro_ppl['mayor']['Fecha de Ingreso'].append(fecha_ingreso)
                registro_ppl['mayor']['Estado de Salud'].append(estado_salud)
                registro_ppl['mayor']['Comportamiento'].append(comportamiento)
                registro_ppl['mayor']['Delito'].append(tipo_delito)
            else:
                messagebox.showwarning("Aviso","Sera trasladado ya que se excedio el limite de capacidad en la estacion.")
                registro_ppl_traslado['mayor']['Nombre'].append(nombre)
                registro_ppl_traslado['mayor']['Cedula'].append(identificacion)
                registro_ppl_traslado['mayor']['Fecha de Ingreso'].append(fecha_ingreso)
                registro_ppl_traslado['mayor']['Estado de Salud'].append(estado_salud)
                registro_ppl_traslado['mayor']['Comportamiento'].append(comportamiento)
                registro_ppl_traslado['mayor']['Delito'].append(tipo_delito)

        cantppl_registrados += 1
        delitos_frecuentes.append(tipo_delito)
        window_registro.destroy()
        messagebox.showinfo("Registro exitoso", "El PPL ha sido registrado con éxito.")

    # Crear la ventana de Tkinter para registro
    window_registro = tk.Toplevel()
    window_registro.title("Registrar PPL")
    window_registro.geometry("600x400")

    # Widgets para registrar PPL
    tk.Label(window_registro, text="Nombre:").pack()
    entry_nombre = tk.Entry(window_registro)
    entry_nombre.pack()

    tk.Label(window_registro, text="Identificación:").pack()
    entry_identificacion = tk.Entry(window_registro)
    entry_identificacion.pack()

    tk.Label(window_registro, text="Estado de Salud:").pack()
    combobox_estado_salud = ttk.Combobox(window_registro, values=["Bueno", "Requiere Atención"])
    combobox_estado_salud.pack()

    tk.Label(window_registro, text="Comportamiento:").pack()
    combobox_comportamiento = ttk.Combobox(window_registro, values=["Bueno", "Malo"])
    combobox_comportamiento.pack()

    tk.Label(window_registro, text="Delito:").pack()
    combobox_delito = ttk.Combobox(window_registro, values=delitos_colombia)
    combobox_delito.pack()

    tk.Label(window_registro, text="¿Es mayor de edad?").pack()
    combobox_edad = ttk.Combobox(window_registro, values=["Sí", "No"])
    combobox_edad.pack()

    tk.Button(window_registro, text="Registrar", command=registrar_ppl).pack()

# Función para generar el reporte
def generar_reporte_ppl():
    reporte = ""

    # Reporte de mayores de edad
    reporte += "PPL Mayores:\n"
    for i in range(len(registro_ppl['mayor']['Nombre'])):
        reporte += f"Nombre: {registro_ppl['mayor']['Nombre'][i]}, Cedula: {registro_ppl['mayor']['Cedula'][i]}, "
        reporte += f"Fecha de Ingreso: {registro_ppl['mayor']['Fecha de Ingreso'][i]}, Estado de Salud: {registro_ppl['mayor']['Estado de Salud'][i]}, "
        reporte += f"Comportamiento: {registro_ppl['mayor']['Comportamiento'][i]}, Delito: {registro_ppl['mayor']['Delito'][i]}\n"
    
    # Reporte de menores de edad
    reporte += "\nPPL Menores:\n"
    for i in range(len(registro_ppl['menor']['Nombre'])):
        reporte += f"Nombre: {registro_ppl['menor']['Nombre'][i]}, Tarjeta identidad: {registro_ppl['menor']['Tarjeta identidad'][i]}, "
        reporte += f"Fecha de Ingreso: {registro_ppl['menor']['Fecha de Ingreso'][i]}, Estado de Salud: {registro_ppl['menor']['Estado de Salud'][i]}, "
        reporte += f"Delito: {registro_ppl['menor']['Delito'][i]}\n"
    
    # Mensaje de traslado de menores según Ley 1098 de 2006
    if len(registro_ppl['menor']['Nombre']) > 0:
        reporte += "\n* Los menores serán trasladados a un centro de rehabilitación conforme a la Ley 1098 de 2006.\n"
    
    # PPL para traslado por exceder capacidad
    reporte += "\nPPL en Traslado por Capacidad Excedida:\n"
    for i in range(len(registro_ppl_traslado['mayor']['Nombre'])):
        reporte += f"Nombre: {registro_ppl_traslado['mayor']['Nombre'][i]}, Cedula: {registro_ppl_traslado['mayor']['Cedula'][i]}, "
        reporte += f"Fecha de Ingreso: {registro_ppl_traslado['mayor']['Fecha de Ingreso'][i]}, Estado de Salud: {registro_ppl_traslado['mayor']['Estado de Salud'][i]}, "
        reporte += f"Comportamiento: {registro_ppl_traslado['mayor']['Comportamiento'][i]}, Delito: {registro_ppl_traslado['mayor']['Delito'][i]}\n"

    for i in range(len(registro_ppl_traslado['menor']['Nombre'])):
        reporte += f"Nombre: {registro_ppl_traslado['menor']['Nombre'][i]}, Tarjeta identidad: {registro_ppl_traslado['menor']['Tarjeta identidad'][i]}, "
        reporte += f"Fecha de Ingreso: {registro_ppl_traslado['menor']['Fecha de Ingreso'][i]}, Estado de Salud: {registro_ppl_traslado['menor']['Estado de Salud'][i]}, "
        reporte += f"Delito: {registro_ppl_traslado['menor']['Delito'][i]}\n"

    # Mostrar el reporte generado
    window_reporte = tk.Toplevel()
    window_reporte.title("Reporte General de PPL")
    window_reporte.geometry("600x400")
    
    text_reporte = tk.Text(window_reporte)
    text_reporte.insert(tk.END, reporte)
    text_reporte.pack()
    
def mostrar_estadisticas_delitos():
    from collections import Counter
    if len(delitos_frecuentes) == 0:
        messagebox.showinfo("Estadísticas de Delitos", "No hay delitos registrados para mostrar estadísticas.")
        return
    
    # Contar frecuencia de cada delito
    conteo_delitos = Counter(delitos_frecuentes)
    reporte_delitos = "Estadísticas de Delitos Cometidos:\n"
    
    for delito, cantidad in conteo_delitos.items():
        reporte_delitos += f"{delito}: {cantidad}\n"

    # Mostrar el resultado en una nueva ventana
    window_estadisticas = tk.Toplevel()
    window_estadisticas.title("Estadísticas de Delitos")
    window_estadisticas.geometry("600x400")
    
    text_estadisticas = tk.Text(window_estadisticas)
    text_estadisticas.insert(tk.END, reporte_delitos)
    text_estadisticas.pack()
# Función para guardar los datos
def guardar_datos(registro_ppl, registro_encargados, cantppl_registrados, registro_ppl_traslado):
    # Verificar si el archivo existe, si no, crear uno nuevo
    if not os.path.exists("GestorPPL.xlsx"):
        workbook = openpyxl.Workbook()
        # Crear las hojas necesarias
        workbook.create_sheet("Minuta")
        workbook.create_sheet("Registro_PPL_mayores")
        workbook.create_sheet("Registro_PPL_menores")
        workbook.create_sheet("Estadistica")
        workbook.create_sheet("PPL_traslado")
        workbook.save("GestorPPL.xlsx")
    # Cargar el archivo de Excel existente o crear uno nuevo
    try:
        workbook = openpyxl.load_workbook("GestorPPL.xlsx")
    except FileNotFoundError:
        workbook = openpyxl.Workbook()
    
    # Crear hojas si no existen
    if "Minuta" not in workbook.sheetnames:
        workbook.create_sheet("Minuta")
    if "Registro_PPL_mayores" not in workbook.sheetnames:
        workbook.create_sheet("Registro_PPL_mayores")
    if "Registro_PPL_menores" not in workbook.sheetnames:
        workbook.create_sheet("Registro_PPL_menores")
    if "Estadistica" not in workbook.sheetnames:
        workbook.create_sheet("Estadistica")
    if "PPL_traslado" not in workbook.sheetnames:
        workbook.create_sheet("PPL_traslado")
    
    # Seleccionar hojas
    hoja = workbook["Minuta"]
    hoja2 = workbook["Registro_PPL_mayores"]
    hoja3 = workbook["Registro_PPL_menores"]
    hoja4 = workbook["Estadistica"]
    hoja5 = workbook["PPL_traslado"]

    # Seleccionar las hojas
    hoja = workbook["Minuta"]
    hoja2 = workbook["Registro_PPL_mayores"]
    hoja3 = workbook["Registro_PPL_menores"]
    hoja4 = workbook["Estadistica"]
    hoja5 = workbook["PPL_traslado"]

    try:
        if len(registro_encargados['suboficial']['Nombre']) != 0 and len(registro_encargados['oficial']['Nombre']) != 0:
            # Unificar celdas para los oficiales
            for i in range(len(registro_encargados['oficial']['Nombre'])):
                hoja.merge_cells(start_row=i + 5, start_column=3, end_row=i + 5, end_column=4)  # C=3, D=4

            # Agregar datos de oficiales a la hoja de Excel
            fila_oficial = 5  # Comenzar a partir de la fila 5
            for i in range(len(registro_encargados['oficial']['Nombre'])):
                hoja[f'A{fila_oficial}'] = registro_encargados['oficial']['Rango'][i]
                hoja[f'B{fila_oficial}'] = registro_encargados['oficial']['Placa'][i]
                hoja[f'C{fila_oficial}'] = registro_encargados['oficial']['Nombre'][i]
                hoja[f'E{fila_oficial}'] = registro_encargados['oficial']['Fecha entrada'][i]
                hoja[f'F{fila_oficial}'] = registro_encargados['oficial']['Turno'][i]
                fila_oficial += 1  # Incrementar el índice de fila para el siguiente oficial

            # Unificar celdas para los suboficiales
            for i in range(len(registro_encargados['suboficial']['Nombre'])):
                hoja.merge_cells(start_row=fila_oficial + i, start_column=3, end_row=fila_oficial + i, end_column=4)  # C=3, D=4

            # Agregar datos de suboficiales a la hoja de Excel
            fila_suboficial = fila_oficial  # Comenzar a partir de la última fila ocupada
            for i in range(len(registro_encargados['suboficial']['Nombre'])):
                hoja[f'A{fila_suboficial}'] = registro_encargados['suboficial']['Rango'][i]
                hoja[f'B{fila_suboficial}'] = registro_encargados['suboficial']['Placa'][i]
                hoja[f'C{fila_suboficial}'] = registro_encargados['suboficial']['Nombre'][i]
                hoja[f'E{fila_suboficial}'] = registro_encargados['suboficial']['Fecha entrada'][i]
                hoja[f'F{fila_suboficial}'] = registro_encargados['suboficial']['Turno'][i]
                fila_suboficial += 1  # Incrementar el índice de fila para el siguiente suboficial
        else:
            print("No hay encargados para registrar.")

        # Registro PPL mayores de edad
        if len(registro_ppl['mayor']['Nombre']) != 0:
            for i in range(len(registro_ppl['mayor']['Nombre'])):
                hoja2.merge_cells(start_row=i + 5, start_column=2, end_row=i + 5, end_column=3)  # B=2,C=3
                hoja2[f'A{i + 5}'] = registro_ppl['mayor']['Cedula'][i]
                hoja2[f'B{i + 5}'] = registro_ppl['mayor']['Nombre'][i]
                hoja2[f'D{i + 5}'] = registro_ppl['mayor']['Fecha de Ingreso'][i]
                hoja2[f'E{i + 5}'] = registro_ppl['mayor']['Comportamiento'][i]
                hoja2[f'F{i + 5}'] = registro_ppl['mayor']['Estado de Salud'][i]
                hoja2[f'G{i + 5}'] = registro_ppl['mayor']['Delito'][i]
        else:
            print("No hay PPLs mayores de edad para registrar.")

        # Registro PPL menores de edad
        if len(registro_ppl['menor']['Nombre']) != 0:
            for i in range(len(registro_ppl['menor']['Nombre'])):
                hoja3.merge_cells(start_row=i + 5, start_column=2, end_row=i + 5, end_column=3)  # B=2,C=3
                hoja3[f'A{i + 5}'] = registro_ppl['menor']['Tarjeta identidad'][i]
                hoja3[f'B{i + 5}'] = registro_ppl['menor']['Nombre'][i]
                hoja3[f'D{i + 5}'] = registro_ppl['menor']['Fecha de Ingreso'][i]
                hoja3[f'E{i + 5}'] = registro_ppl['menor']['Estado de Salud'][i]
                hoja3[f'F{i + 5}'] = registro_ppl['menor']['Delito'][i]

        # Registro PPLs para traslado
        if len(registro_ppl_traslado['mayor']['Nombre']) != 0:  # Registrar mayores de edad
            print("Registros de PPLs mayores de edad para traslado: \n")
            for i in range(len(registro_ppl_traslado['mayor']['Nombre'])):
                hoja5.merge_cells(start_row=i + 5, start_column=2, end_row=i + 5, end_column=3)  # B=2, C=3
                hoja5[f'A{i + 5}'] = registro_ppl_traslado['mayor']['Cedula'][i]
                hoja5[f'B{i + 5}'] = registro_ppl_traslado['mayor']['Nombre'][i]
                hoja5[f'D{i + 5}'] = registro_ppl_traslado['mayor']['Fecha de Ingreso'][i]
                hoja5[f'E{i + 5}'] = registro_ppl_traslado['mayor']['Comportamiento'][i]
                hoja5[f'F{i + 5}'] = registro_ppl_traslado['mayor']['Estado de Salud'][i]
                hoja5[f'G{i + 5}'] = registro_ppl_traslado['mayor']['Delito'][i]

        if len(registro_ppl_traslado['menor']['Nombre']) != 0:  # Registrar menores de edad
            for i in range(len(registro_ppl_traslado['menor']['Nombre'])):
                hoja5.merge_cells(start_row=i + 5, start_column=2, end_row=i + 5, end_column=3)  # B=2, C=3
                hoja5[f'A{i + 5}'] = registro_ppl_traslado['menor']['Tarjeta identidad'][i]
                hoja5[f'B{i + 5}'] = registro_ppl_traslado['menor']['Nombre'][i]
                hoja5[f'D{i + 5}'] = registro_ppl_traslado['menor']['Fecha de Ingreso'][i]
                hoja5[f'E{i + 5}'] = registro_ppl_traslado['menor']['Estado de Salud'][i]
                hoja5[f'F{i + 5}'] = registro_ppl_traslado['menor']['Delito'][i]

        if len(registro_ppl_traslado['mayor']['Nombre']) == 0 and len(registro_ppl_traslado['menor']['Nombre']) == 0:
            messagebox.showinfo("Aviso", "No hay PPLs pendientes para trasladar.")

        # Verificar que la lista no esté vacía
        if len(delitos_frecuentes) != 0:
           
            # Contar la frecuencia de los delitos
            frecuencia_delitos = Counter(delitos_frecuentes)

            # Encontrar la primera fila vacía en la columna A
            fila_inicio = 1
            for fila in range(1, hoja4.max_row + 2):  # Recorre todas las filas existentes
                if hoja4[f'A{fila}'].value is None:  # Si la celda en la columna A está vacía
                    fila_inicio = fila
                    break

            # Agregar los datos a partir de la primera fila vacía
            for delito, frecuencia in frecuencia_delitos.items():
                hoja4[f'A{fila_inicio}'] = delito
                hoja4[f'B{fila_inicio}'] = frecuencia
                hoja4[f'C{fila_inicio}'] = cantppl_registrados
                fila_inicio += 1  # Avanzar a la siguiente fila

        # Guardar cambios en el archivo de Excel
        workbook.save("GestorPPL.xlsx")
        messagebox.showinfo("Éxito", "Datos guardados exitosamente en GestorPPL.xlsx")

    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error al guardar los datos: {e}")

# Crear la ventana principal
root = tk.Tk()
root.title("Gestión de PPL")
root.geometry("600x400")

# Etiqueta de bienvenida
tk.Label(root, text="Sistema de Gestión de Personas Privadas de Libertad (PPL)",
        font=("Arial", 14), wraplength=500, justify="center").pack(pady=10)
# Botones principales
btn_registrar_suboficial = Button(root, text="Registrar Suboficial", width=30, command=mostrar_ventana_suboficial)
btn_registrar_suboficial.pack(pady=5)

btn_registrar_oficial = Button(root, text="Registrar Oficial",width=30, command=lambda: mostrar_ventana_oficial() if btn_registrar_suboficial['state'] == DISABLED else None)
btn_registrar_oficial.pack(pady=5)
tk.Button(root, text="Registrar PPL", width=30,
        command=lambda: abrir_registro_ppl(capacidad_ppls)).pack(pady=5) # Ejemplo de capacidad máxima de 20 PPLs
tk.Button(root, text="Generar Reporte", width=30, command=generar_reporte_ppl).pack(pady=5)
tk.Button(root, text="Estadísticas de Delitos", width=30, command=mostrar_estadisticas_delitos).pack(pady=5)
tk.Button(root, text="Guardar Datos", width=30,command=lambda: guardar_datos(registro_ppl, registro_encargados, cantppl_registrados, registro_ppl_traslado)).pack(pady=5)
tk.Button(root, text="Salir", width=30, command=root.destroy).pack(pady=20)
# Iniciar el bucle principal
root.mainloop()