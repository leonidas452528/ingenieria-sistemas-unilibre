import tkinter as tk
from tkinter import Entry, Button, Label, StringVar, Toplevel, ttk, messagebox, DISABLED, Frame
from datetime import datetime
import pandas as pd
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

def determinar_turno():
    hora_actual = datetime.now().hour

    if 21 <= hora_actual < 6:
        return "Primer turno."
    elif 6 <= hora_actual < 13:
        return "Segundo turno."
    elif 13 <= hora_actual < 21:
        return "Tercer turno."
    
def mostrar_ventana_suboficial():
    ventana_suboficial = Toplevel(root)
    ventana_suboficial.geometry("500x500")
    ventana_suboficial.title("Registro de Suboficial")
    ventana_suboficial.configure(bg='#f0f0f0')
    ventana_suboficial.resizable(False, False)

    # Título de la ventana
    titulo = Label(ventana_suboficial, text="REGISTRO DE SUBOFICIAL", 
                   font=('Arial', 14, 'bold'), 
                   bg='#f0f0f0', 
                   fg='#2c3e50')
    titulo.pack(pady=20)

    # Frame para el contenido
    frame_contenido = Frame(ventana_suboficial, bg='#f0f0f0')
    frame_contenido.pack(expand=True, fill='both', padx=30, pady=10)

    # Información automática
    Label(frame_contenido, text="Fecha de Entrada:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    Label(frame_contenido, text=fecha_actual, 
          font=('Arial', 10), 
          bg='#f0f0f0', 
          fg='#7f8c8d').pack(anchor='w', pady=(0, 15))

    turno_actual = determinar_turno()
    Label(frame_contenido, text="Turno:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    Label(frame_contenido, text=turno_actual, 
          font=('Arial', 10), 
          bg='#f0f0f0', 
          fg='#7f8c8d').pack(anchor='w', pady=(0, 20))

    # Campos de entrada
    Label(frame_contenido, text="Rango:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    
    # Listbox para rangos de suboficiales
    rangos_suboficiales = ['PT', 'SI', 'IT', 'IJ', 'SC', 'CM']
    rango_var = StringVar()
    rango_combobox = ttk.Combobox(frame_contenido, textvariable=rango_var, 
                                  values=rangos_suboficiales, 
                                  font=('Arial', 10), width=27, state='readonly')
    rango_combobox.pack(anchor='w', pady=(5, 15))

    Label(frame_contenido, text="Placa:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    placa_entry = Entry(frame_contenido, font=('Arial', 10), width=30)
    placa_entry.pack(anchor='w', pady=(5, 15))

    Label(frame_contenido, text="Nombres y Apellidos:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    nombre_entry = Entry(frame_contenido, font=('Arial', 10), width=30)
    nombre_entry.pack(anchor='w', pady=(5, 20))

    def registrar_suboficial():
        rango = rango_var.get()
        placa = placa_entry.get()
        nombre = nombre_entry.get()
        if rango and placa and nombre:
            registrar_datos_encargados_suboficial(rango, placa, nombre, fecha_actual, turno_actual)
            ventana_suboficial.destroy()
            mostrar_ventana_oficial()
        else:
            messagebox.showwarning("Advertencia", "Por favor complete todos los campos.")

    # Botón de registro
    btn_registrar = Button(frame_contenido, text="Registrar Suboficial", 
                          command=registrar_suboficial,
                          font=('Arial', 10, 'bold'),
                          bg='#3498db', fg='white',
                          padx=20, pady=5)
    btn_registrar.pack(pady=20)

def registrar_datos_encargados_suboficial(rango, placa, nombre, fecha_entrada, turno):
    registro_encargados['suboficial']['Rango'].append(rango)
    registro_encargados['suboficial']['Placa'].append(placa)
    registro_encargados['suboficial']['Nombre'].append(nombre)
    registro_encargados['suboficial']['Fecha entrada'].append(fecha_entrada)
    registro_encargados['suboficial']['Turno'].append(turno)
    # Desactiva botón de registrar suboficial
    btn_registrar_suboficial.config(state=DISABLED)

def mostrar_ventana_oficial():
    ventana_oficial = Toplevel(root)
    ventana_oficial.geometry("500x600")
    ventana_oficial.title("Registro de Oficial")
    ventana_oficial.configure(bg='#f0f0f0')
    ventana_oficial.resizable(False, False)

    # Título de la ventana
    titulo = Label(ventana_oficial, text="REGISTRO DE OFICIAL", 
                   font=('Arial', 14, 'bold'), 
                   bg='#f0f0f0', 
                   fg='#2c3e50')
    titulo.pack(pady=20)

    # Frame para el contenido
    frame_contenido = Frame(ventana_oficial, bg='#f0f0f0')
    frame_contenido.pack(expand=True, fill='both', padx=30, pady=10)

    # Información automática
    Label(frame_contenido, text="Fecha de Entrada:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    Label(frame_contenido, text=fecha_actual, 
          font=('Arial', 10), 
          bg='#f0f0f0', 
          fg='#7f8c8d').pack(anchor='w', pady=(0, 15))

    turno_actual = determinar_turno()
    Label(frame_contenido, text="Turno:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    Label(frame_contenido, text=turno_actual, 
          font=('Arial', 10), 
          bg='#f0f0f0', 
          fg='#7f8c8d').pack(anchor='w', pady=(0, 20))

    # Campos de entrada
    Label(frame_contenido, text="Rango:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    
    # Listbox para rangos de oficiales
    rangos_oficiales = ['ST', 'TE', 'CT', 'MY', 'TC', 'CR', 'BG', 'MG', 'GE']
    rango_var = StringVar()
    rango_combobox = ttk.Combobox(frame_contenido, textvariable=rango_var, 
                                  values=rangos_oficiales, 
                                  font=('Arial', 10), width=27, state='readonly')
    rango_combobox.pack(anchor='w', pady=(5, 15))

    Label(frame_contenido, text="Placa:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    placa_entry = Entry(frame_contenido, font=('Arial', 10), width=30)
    placa_entry.pack(anchor='w', pady=(5, 15))

    Label(frame_contenido, text="Nombres y Apellidos:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    nombre_entry = Entry(frame_contenido, font=('Arial', 10), width=30)
    nombre_entry.pack(anchor='w', pady=(5, 15))

    Label(frame_contenido, text="Capacidad Máxima de PPLs:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    capacidad_entry = Entry(frame_contenido, font=('Arial', 10), width=30)
    capacidad_entry.pack(anchor='w', pady=(5, 15))

    Label(frame_contenido, text="Estado de la Infraestructura:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    estado_var = StringVar()
    estado_combobox = ttk.Combobox(frame_contenido, textvariable=estado_var, 
                                   font=('Arial', 10), width=27)
    estado_combobox['values'] = ("Bueno", "Regular", "Malo")
    estado_combobox.pack(anchor='w', pady=(5, 20))

    def registrar_oficial():
        rango = rango_var.get()
        placa = placa_entry.get()
        nombre = nombre_entry.get()
        capacidad_maxima = capacidad_entry.get()
        estado_infraestructura = estado_var.get()
        
        if rango and placa and nombre and capacidad_maxima and estado_infraestructura:
            try:
                int(capacidad_maxima)  # Validar que sea un número
                registrar_datos_encargados_oficial(rango, placa, nombre, fecha_actual, turno_actual, capacidad_maxima, estado_infraestructura)
                ventana_oficial.destroy()
                messagebox.showinfo("Éxito", "Oficial registrado correctamente")
            except ValueError:
                messagebox.showerror("Error", "La capacidad debe ser un número válido")
        else:
            messagebox.showwarning("Advertencia", "Por favor complete todos los campos.")

    # Frame para los botones
    frame_botones = Frame(frame_contenido, bg='#f0f0f0')
    frame_botones.pack(fill='x', pady=20)

    # Botón de registro
    btn_registrar = Button(frame_botones, text="Registrar Oficial", 
                          command=registrar_oficial,
                          font=('Arial', 10, 'bold'),
                          bg='#27ae60', fg='white',
                          padx=20, pady=5)
    btn_registrar.pack(side='left', padx=(0, 10))

    # Botón de guardar datos
    btn_guardar = Button(frame_botones, text="Guardar Datos", 
                         command=lambda: guardar_datos([], registro_ppl, registro_encargados, cantppl_registrados, registro_ppl_traslado),
                         font=('Arial', 10, 'bold'),
                         bg='#e67e22', fg='white',
                         padx=20, pady=5)
    btn_guardar.pack(side='left')

def registrar_datos_encargados_oficial(rango, placa, nombre, fecha_entrada, turno, capacidad_maxima, estado_infraestructura):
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

        if not all([nombre, identificacion, estado_salud, comportamiento, tipo_delito, preguntar_edad]):
            messagebox.showwarning("Advertencia", "Por favor complete todos los campos.")
            return

        if preguntar_edad == "No":
            if cantppl_registrados < capacidad_maxima:
                registro_ppl['menor']['Nombre'].append(nombre)
                registro_ppl['menor']['Tarjeta identidad'].append(identificacion)
                registro_ppl['menor']['Fecha de Ingreso'].append(fecha_ingreso)
                registro_ppl['menor']['Estado de Salud'].append(estado_salud)
                registro_ppl['menor']['Delito'].append(tipo_delito)
            else:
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
                registro_ppl_traslado['mayor']['Nombre'].append(nombre)
                registro_ppl_traslado['mayor']['Cedula'].append(identificacion)
                registro_ppl_traslado['mayor']['Fecha de Ingreso'].append(fecha_ingreso)
                registro_ppl_traslado['mayor']['Estado de Salud'].append(estado_salud)
                registro_ppl_traslado['mayor']['Comportamiento'].append(comportamiento)
                registro_ppl_traslado['mayor']['Delito'].append(tipo_delito)

        cantppl_registrados += 1
        window_registro.destroy()
        messagebox.showinfo("Registro exitoso", "El PPL ha sido registrado con éxito.")

    # Crear la ventana de Tkinter para registro
    window_registro = tk.Toplevel()
    window_registro.title("Registro de PPL")
    window_registro.geometry("600x700")
    window_registro.configure(bg='#f0f0f0')
    window_registro.resizable(False, False)

    # Título de la ventana
    titulo = Label(window_registro, text="REGISTRO DE PERSONA PRIVADA DE LA LIBERTAD", 
                   font=('Arial', 14, 'bold'), 
                   bg='#f0f0f0', 
                   fg='#2c3e50')
    titulo.pack(pady=20)

    # Frame para el contenido
    frame_contenido = Frame(window_registro, bg='#f0f0f0')
    frame_contenido.pack(expand=True, fill='both', padx=30, pady=10)

    # Información automática
    Label(frame_contenido, text="Fecha de Ingreso:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    fecha_ingreso = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    Label(frame_contenido, text=fecha_ingreso, 
          font=('Arial', 10), 
          bg='#f0f0f0', 
          fg='#7f8c8d').pack(anchor='w', pady=(0, 20))

    # Campos de entrada
    Label(frame_contenido, text="Nombre Completo:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    entry_nombre = Entry(frame_contenido, font=('Arial', 10), width=40)
    entry_nombre.pack(anchor='w', pady=(5, 15))

    Label(frame_contenido, text="Identificación:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    entry_identificacion = Entry(frame_contenido, font=('Arial', 10), width=40)
    entry_identificacion.pack(anchor='w', pady=(5, 15))

    Label(frame_contenido, text="¿Es mayor de edad?", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    combobox_edad = ttk.Combobox(frame_contenido, values=["Sí", "No"], 
                                font=('Arial', 10), width=37, state='readonly')
    combobox_edad.pack(anchor='w', pady=(5, 15))

    Label(frame_contenido, text="Estado de Salud:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    combobox_estado_salud = ttk.Combobox(frame_contenido, values=["Bueno", "Requiere Atención"], 
                                        font=('Arial', 10), width=37, state='readonly')
    combobox_estado_salud.pack(anchor='w', pady=(5, 15))

    Label(frame_contenido, text="Comportamiento:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    combobox_comportamiento = ttk.Combobox(frame_contenido, values=["Bueno", "Malo"], 
                                           font=('Arial', 10), width=37, state='readonly')
    combobox_comportamiento.pack(anchor='w', pady=(5, 15))

    Label(frame_contenido, text="Delito:", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w')
    combobox_delito = ttk.Combobox(frame_contenido, values=delitos_colombia, 
                                   font=('Arial', 10), width=37, state='readonly')
    combobox_delito.pack(anchor='w', pady=(5, 20))

    # Botón de registro
    btn_registrar = Button(frame_contenido, text="Registrar PPL", 
                          command=registrar_ppl,
                          font=('Arial', 10, 'bold'),
                          bg='#8e44ad', fg='white',
                          padx=30, pady=8)
    btn_registrar.pack(pady=20)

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
    window_reporte.geometry("800x600")
    window_reporte.configure(bg='#f0f0f0')
    window_reporte.resizable(True, True)

    # Título de la ventana
    titulo = Label(window_reporte, text="REPORTE GENERAL DE PPL", 
                   font=('Arial', 14, 'bold'), 
                   bg='#f0f0f0', 
                   fg='#2c3e50')
    titulo.pack(pady=20)

    # Frame para el contenido
    frame_contenido = Frame(window_reporte, bg='#f0f0f0')
    frame_contenido.pack(expand=True, fill='both', padx=20, pady=10)

    # Información del reporte
    info_reporte = Label(frame_contenido, text=f"Reporte generado el: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}", 
                         font=('Arial', 10, 'italic'), 
                         bg='#f0f0f0', 
                         fg='#7f8c8d')
    info_reporte.pack(anchor='w', pady=(0, 10))

    # Área de texto con scrollbar
    frame_texto = Frame(frame_contenido, bg='#f0f0f0')
    frame_texto.pack(expand=True, fill='both')

    text_reporte = tk.Text(frame_texto, font=('Consolas', 10), wrap='word', 
                           bg='white', fg='#2c3e50', padx=10, pady=10)
    scrollbar = tk.Scrollbar(frame_texto, orient='vertical', command=text_reporte.yview)
    text_reporte.configure(yscrollcommand=scrollbar.set)

    text_reporte.insert(tk.END, reporte)
    text_reporte.config(state='disabled')  # Hacer el texto de solo lectura

    text_reporte.pack(side='left', expand=True, fill='both')
    scrollbar.pack(side='right', fill='y')

    # Frame para botones
    frame_botones = Frame(frame_contenido, bg='#f0f0f0')
    frame_botones.pack(fill='x', pady=20)

    # Botón para cerrar
    btn_cerrar = Button(frame_botones, text="Cerrar", 
                       command=window_reporte.destroy,
                       font=('Arial', 10, 'bold'),
                       bg='#95a5a6', fg='white',
                       padx=20, pady=5)
    btn_cerrar.pack(side='right')
    
def mostrar_estadisticas_delitos():
    from collections import Counter
    
    # Contar delitos registrados en ambos grupos (mayores y menores)
    delitos = registro_ppl['mayor']['Delito'] + registro_ppl['menor']['Delito']
    if not delitos:
        messagebox.showinfo("Estadísticas de Delitos", "No hay delitos registrados para mostrar estadísticas.")
        return
    
    # Contar frecuencia de cada delito
    conteo_delitos = Counter(delitos)
    reporte_delitos = "ESTADÍSTICAS DE DELITOS COMETIDOS\n"
    reporte_delitos += "=" * 50 + "\n\n"
    
    # Ordenar por frecuencia (delitos más frecuentes primero)
    delitos_ordenados = sorted(conteo_delitos.items(), key=lambda x: x[1], reverse=True)
    
    for delito, cantidad in delitos_ordenados:
        porcentaje = (cantidad / len(delitos)) * 100
        reporte_delitos += f"• {delito}: {cantidad} casos ({porcentaje:.1f}%)\n"
    
    reporte_delitos += f"\nTotal de casos registrados: {len(delitos)}\n"
    reporte_delitos += f"Total de delitos únicos: {len(conteo_delitos)}\n"

    # Mostrar el resultado en una nueva ventana
    window_estadisticas = tk.Toplevel()
    window_estadisticas.title("Estadísticas de Delitos")
    window_estadisticas.geometry("700x500")
    window_estadisticas.configure(bg='#f0f0f0')
    window_estadisticas.resizable(True, True)

    # Título de la ventana
    titulo = Label(window_estadisticas, text="ESTADÍSTICAS DE DELITOS", 
                   font=('Arial', 14, 'bold'), 
                   bg='#f0f0f0', 
                   fg='#2c3e50')
    titulo.pack(pady=20)

    # Frame para el contenido
    frame_contenido = Frame(window_estadisticas, bg='#f0f0f0')
    frame_contenido.pack(expand=True, fill='both', padx=20, pady=10)

    # Información del reporte
    info_estadisticas = Label(frame_contenido, text=f"Estadísticas generadas el: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}", 
                              font=('Arial', 10, 'italic'), 
                              bg='#f0f0f0', 
                              fg='#7f8c8d')
    info_estadisticas.pack(anchor='w', pady=(0, 10))

    # Área de texto con scrollbar
    frame_texto = Frame(frame_contenido, bg='#f0f0f0')
    frame_texto.pack(expand=True, fill='both')

    text_estadisticas = tk.Text(frame_texto, font=('Consolas', 11), wrap='word', 
                                bg='white', fg='#2c3e50', padx=15, pady=15)
    scrollbar = tk.Scrollbar(frame_texto, orient='vertical', command=text_estadisticas.yview)
    text_estadisticas.configure(yscrollcommand=scrollbar.set)

    text_estadisticas.insert(tk.END, reporte_delitos)
    text_estadisticas.config(state='disabled')  # Hacer el texto de solo lectura

    text_estadisticas.pack(side='left', expand=True, fill='both')
    scrollbar.pack(side='right', fill='y')

    # Frame para botones
    frame_botones = Frame(frame_contenido, bg='#f0f0f0')
    frame_botones.pack(fill='x', pady=20)

    # Botón para cerrar
    btn_cerrar = Button(frame_botones, text="Cerrar", 
                       command=window_estadisticas.destroy,
                       font=('Arial', 10, 'bold'),
                       bg='#95a5a6', fg='white',
                       padx=20, pady=5)
    btn_cerrar.pack(side='right')

# Función para importar datos de archivos Excel existentes
def importar_datos_excel():
    from tkinter import filedialog
    
    # Abrir diálogo para seleccionar archivo
    archivo_path = filedialog.askopenfilename(
        title="Seleccionar archivo Excel",
        filetypes=[("Archivos Excel", "*.xlsx *.xls"), ("Todos los archivos", "*.*")]
    )
    
    if not archivo_path:
        return
    
    try:
        # Leer el archivo Excel
        df_minuta = pd.read_excel(archivo_path, sheet_name='Minuta')
        df_mayores = pd.read_excel(archivo_path, sheet_name='Registro_PPL_mayores')
        df_menores = pd.read_excel(archivo_path, sheet_name='Registro_PPL_menores')
        df_traslado = pd.read_excel(archivo_path, sheet_name='PPL_traslado')
        df_estadistica = pd.read_excel(archivo_path, sheet_name='Estadistica')
        
        # Limpiar datos existentes
        global registro_encargados, registro_ppl, registro_ppl_traslado, cantppl_registrados
        
        # Reiniciar diccionarios
        registro_encargados = {
            'suboficial': {'Rango': [], 'Placa': [], 'Nombre': [], 'Fecha entrada': [], 'Turno': []},
            'oficial': {'Rango': [], 'Placa': [], 'Nombre': [], 'Fecha entrada': [], 'Turno': []}
        }
        
        registro_ppl = {
            'mayor': {'Nombre': [], 'Cedula': [], 'Fecha de Ingreso': [], 'Estado de Salud': [], 'Comportamiento': [], 'Delito': []},
            'menor': {'Nombre': [], 'Tarjeta identidad': [], 'Fecha de Ingreso': [], 'Estado de Salud': [], 'Delito': []}
        }
        
        registro_ppl_traslado = {
            'mayor': {'Nombre': [], 'Cedula': [], 'Fecha de Ingreso': [], 'Estado de Salud': [], 'Comportamiento': [], 'Delito': []},
            'menor': {'Nombre': [], 'Tarjeta identidad': [], 'Fecha de Ingreso': [], 'Estado de Salud': [], 'Delito': []}
        }
        
        # Importar datos de Minuta (Encargados)
        if not df_minuta.empty:
            for _, row in df_minuta.iterrows():
                if pd.notna(row.get('Rango')) and pd.notna(row.get('Placa')):
                    if row['Rango'] in ['PT', 'SI', 'IT', 'IJ', 'SC', 'CM']:  # Suboficiales
                        registro_encargados['suboficial']['Rango'].append(row['Rango'])
                        registro_encargados['suboficial']['Placa'].append(row['Placa'])
                        registro_encargados['suboficial']['Nombre'].append(row['Nombre'])
                        registro_encargados['suboficial']['Fecha entrada'].append(row['Fecha_entrada'])
                        registro_encargados['suboficial']['Turno'].append(row['Turno'])
                    elif row['Rango'] in ['ST', 'TE', 'CT', 'MY', 'TC', 'CR', 'BG', 'MG', 'GE']:  # Oficiales
                        registro_encargados['oficial']['Rango'].append(row['Rango'])
                        registro_encargados['oficial']['Placa'].append(row['Placa'])
                        registro_encargados['oficial']['Nombre'].append(row['Nombre'])
                        registro_encargados['oficial']['Fecha entrada'].append(row['Fecha_entrada'])
                        registro_encargados['oficial']['Turno'].append(row['Turno'])
        
        # Importar datos de PPL Mayores
        if not df_mayores.empty:
            for _, row in df_mayores.iterrows():
                if pd.notna(row.get('Nombre')):
                    registro_ppl['mayor']['Nombre'].append(row['Nombre'])
                    registro_ppl['mayor']['Cedula'].append(row['Cedula'])
                    registro_ppl['mayor']['Fecha de Ingreso'].append(row['Fecha_Ingreso'])
                    registro_ppl['mayor']['Estado de Salud'].append(row['Estado_Salud'])
                    registro_ppl['mayor']['Comportamiento'].append(row['Comportamiento'])
                    registro_ppl['mayor']['Delito'].append(row['Delito'])
        
        # Importar datos de PPL Menores
        if not df_menores.empty:
            for _, row in df_menores.iterrows():
                if pd.notna(row.get('Nombre')):
                    registro_ppl['menor']['Nombre'].append(row['Nombre'])
                    registro_ppl['menor']['Tarjeta identidad'].append(row['Tarjeta_identidad'])
                    registro_ppl['menor']['Fecha de Ingreso'].append(row['Fecha_Ingreso'])
                    registro_ppl['menor']['Estado de Salud'].append(row['Estado_Salud'])
                    registro_ppl['menor']['Delito'].append(row['Delito'])
        
        # Importar datos de PPL Traslado
        if not df_traslado.empty:
            for _, row in df_traslado.iterrows():
                if pd.notna(row.get('Nombre')):
                    if row.get('Tipo') == 'Mayor':
                        registro_ppl_traslado['mayor']['Nombre'].append(row['Nombre'])
                        registro_ppl_traslado['mayor']['Cedula'].append(row['Identificacion'])
                        registro_ppl_traslado['mayor']['Fecha de Ingreso'].append(row['Fecha_Ingreso'])
                        registro_ppl_traslado['mayor']['Estado de Salud'].append(row['Estado_Salud'])
                        registro_ppl_traslado['mayor']['Comportamiento'].append(row['Comportamiento'])
                        registro_ppl_traslado['mayor']['Delito'].append(row['Delito'])
                    elif row.get('Tipo') == 'Menor':
                        registro_ppl_traslado['menor']['Nombre'].append(row['Nombre'])
                        registro_ppl_traslado['menor']['Tarjeta identidad'].append(row['Identificacion'])
                        registro_ppl_traslado['menor']['Fecha de Ingreso'].append(row['Fecha_Ingreso'])
                        registro_ppl_traslado['menor']['Estado de Salud'].append(row['Estado_Salud'])
                        registro_ppl_traslado['menor']['Delito'].append(row['Delito'])
        
        # Actualizar contador de PPL
        cantppl_registrados = len(registro_ppl['mayor']['Nombre']) + len(registro_ppl['menor']['Nombre'])
        
        # Actualizar información de capacidad si hay oficiales registrados
        if len(registro_encargados['oficial']['Nombre']) > 0:
            actualizar_info_capacidad()
        
        # Mostrar resumen de datos importados
        mostrar_resumen_importacion(archivo_path)
        
        messagebox.showinfo("Éxito", f"Datos importados correctamente desde:\n{archivo_path}")
        
    except Exception as e:
        messagebox.showerror("Error", f"Error al importar el archivo:\n{str(e)}")

def mostrar_resumen_importacion(archivo_path):
    """Mostrar resumen de los datos importados"""
    ventana_resumen = tk.Toplevel()
    ventana_resumen.title("Resumen de Importación")
    ventana_resumen.geometry("600x500")
    ventana_resumen.configure(bg='#f0f0f0')
    ventana_resumen.resizable(False, False)

    # Título
    titulo = Label(ventana_resumen, text="RESUMEN DE DATOS IMPORTADOS", 
                   font=('Arial', 14, 'bold'), 
                   bg='#f0f0f0', 
                   fg='#2c3e50')
    titulo.pack(pady=20)

    # Frame para el contenido
    frame_contenido = Frame(ventana_resumen, bg='#f0f0f0')
    frame_contenido.pack(expand=True, fill='both', padx=30, pady=10)

    # Información del archivo
    Label(frame_contenido, text=f"Archivo: {archivo_path.split('/')[-1]}", 
          font=('Arial', 10, 'bold'), 
          bg='#f0f0f0', 
          fg='#34495e').pack(anchor='w', pady=(0, 10))

    # Resumen de datos
    resumen_texto = f"""
DATOS IMPORTADOS:

👮 PERSONAL REGISTRADO:
• Suboficiales: {len(registro_encargados['suboficial']['Nombre'])}
• Oficiales: {len(registro_encargados['oficial']['Nombre'])}

👥 PPL REGISTRADOS:
• Mayores de edad: {len(registro_ppl['mayor']['Nombre'])}
• Menores de edad: {len(registro_ppl['menor']['Nombre'])}

🚚 PPL EN TRASLADO:
• Mayores: {len(registro_ppl_traslado['mayor']['Nombre'])}
• Menores: {len(registro_ppl_traslado['menor']['Nombre'])}

📊 TOTAL GENERAL:
• Total PPL registrados: {cantppl_registrados}
• Total personal: {len(registro_encargados['suboficial']['Nombre']) + len(registro_encargados['oficial']['Nombre'])}
"""

    text_resumen = tk.Text(frame_contenido, font=('Arial', 11), wrap='word', 
                          bg='white', fg='#2c3e50', padx=15, pady=15, height=15)
    text_resumen.insert(tk.END, resumen_texto)
    text_resumen.config(state='disabled')
    text_resumen.pack(expand=True, fill='both', pady=(0, 20))

    # Botón para cerrar
    btn_cerrar = Button(frame_contenido, text="Cerrar", 
                       command=ventana_resumen.destroy,
                       font=('Arial', 10, 'bold'),
                       bg='#95a5a6', fg='white',
                       padx=20, pady=5)
    btn_cerrar.pack()

# Función para visualizar datos importados en detalle
def visualizar_datos_importados():
    """Mostrar una vista detallada de todos los datos importados"""
    ventana_visualizacion = tk.Toplevel()
    ventana_visualizacion.title("Visualización de Datos")
    ventana_visualizacion.geometry("1000x700")
    ventana_visualizacion.configure(bg='#f0f0f0')
    ventana_visualizacion.resizable(True, True)

    # Título
    titulo = Label(ventana_visualizacion, text="VISUALIZACIÓN DE DATOS IMPORTADOS", 
                   font=('Arial', 14, 'bold'), 
                   bg='#f0f0f0', 
                   fg='#2c3e50')
    titulo.pack(pady=20)

    # Frame principal con notebook (pestañas)
    notebook = ttk.Notebook(ventana_visualizacion)
    notebook.pack(expand=True, fill='both', padx=20, pady=10)

    # Pestaña 1: Personal
    frame_personal = Frame(notebook, bg='#f0f0f0')
    notebook.add(frame_personal, text="👮 Personal")

    # Crear Treeview para personal
    tree_personal = ttk.Treeview(frame_personal, columns=('Rango', 'Placa', 'Nombre', 'Fecha', 'Turno'), show='headings')
    tree_personal.heading('Rango', text='Rango')
    tree_personal.heading('Placa', text='Placa')
    tree_personal.heading('Nombre', text='Nombre')
    tree_personal.heading('Fecha', text='Fecha Entrada')
    tree_personal.heading('Turno', text='Turno')

    # Agregar datos de suboficiales
    for i in range(len(registro_encargados['suboficial']['Nombre'])):
        tree_personal.insert('', 'end', values=(
            registro_encargados['suboficial']['Rango'][i],
            registro_encargados['suboficial']['Placa'][i],
            registro_encargados['suboficial']['Nombre'][i],
            registro_encargados['suboficial']['Fecha entrada'][i],
            registro_encargados['suboficial']['Turno'][i]
        ))

    # Agregar datos de oficiales
    for i in range(len(registro_encargados['oficial']['Nombre'])):
        tree_personal.insert('', 'end', values=(
            registro_encargados['oficial']['Rango'][i],
            registro_encargados['oficial']['Placa'][i],
            registro_encargados['oficial']['Nombre'][i],
            registro_encargados['oficial']['Fecha entrada'][i],
            registro_encargados['oficial']['Turno'][i]
        ))

    tree_personal.pack(expand=True, fill='both', padx=10, pady=10)

    # Pestaña 2: PPL Mayores
    frame_mayores = Frame(notebook, bg='#f0f0f0')
    notebook.add(frame_mayores, text="👨 PPL Mayores")

    tree_mayores = ttk.Treeview(frame_mayores, columns=('Cedula', 'Nombre', 'Fecha', 'Salud', 'Comportamiento', 'Delito'), show='headings')
    tree_mayores.heading('Cedula', text='Cédula')
    tree_mayores.heading('Nombre', text='Nombre')
    tree_mayores.heading('Fecha', text='Fecha Ingreso')
    tree_mayores.heading('Salud', text='Estado Salud')
    tree_mayores.heading('Comportamiento', text='Comportamiento')
    tree_mayores.heading('Delito', text='Delito')

    for i in range(len(registro_ppl['mayor']['Nombre'])):
        tree_mayores.insert('', 'end', values=(
            registro_ppl['mayor']['Cedula'][i],
            registro_ppl['mayor']['Nombre'][i],
            registro_ppl['mayor']['Fecha de Ingreso'][i],
            registro_ppl['mayor']['Estado de Salud'][i],
            registro_ppl['mayor']['Comportamiento'][i],
            registro_ppl['mayor']['Delito'][i]
        ))

    tree_mayores.pack(expand=True, fill='both', padx=10, pady=10)

    # Pestaña 3: PPL Menores
    frame_menores = Frame(notebook, bg='#f0f0f0')
    notebook.add(frame_menores, text="👶 PPL Menores")

    tree_menores = ttk.Treeview(frame_menores, columns=('Tarjeta', 'Nombre', 'Fecha', 'Salud', 'Delito'), show='headings')
    tree_menores.heading('Tarjeta', text='Tarjeta Identidad')
    tree_menores.heading('Nombre', text='Nombre')
    tree_menores.heading('Fecha', text='Fecha Ingreso')
    tree_menores.heading('Salud', text='Estado Salud')
    tree_menores.heading('Delito', text='Delito')

    for i in range(len(registro_ppl['menor']['Nombre'])):
        tree_menores.insert('', 'end', values=(
            registro_ppl['menor']['Tarjeta identidad'][i],
            registro_ppl['menor']['Nombre'][i],
            registro_ppl['menor']['Fecha de Ingreso'][i],
            registro_ppl['menor']['Estado de Salud'][i],
            registro_ppl['menor']['Delito'][i]
        ))

    tree_menores.pack(expand=True, fill='both', padx=10, pady=10)

    # Pestaña 4: PPL Traslado
    frame_traslado = Frame(notebook, bg='#f0f0f0')
    notebook.add(frame_traslado, text="🚚 PPL Traslado")

    tree_traslado = ttk.Treeview(frame_traslado, columns=('Tipo', 'Identificacion', 'Nombre', 'Fecha', 'Salud', 'Comportamiento', 'Delito'), show='headings')
    tree_traslado.heading('Tipo', text='Tipo')
    tree_traslado.heading('Identificacion', text='Identificación')
    tree_traslado.heading('Nombre', text='Nombre')
    tree_traslado.heading('Fecha', text='Fecha Ingreso')
    tree_traslado.heading('Salud', text='Estado Salud')
    tree_traslado.heading('Comportamiento', text='Comportamiento')
    tree_traslado.heading('Delito', text='Delito')

    # Agregar datos de traslado mayores
    for i in range(len(registro_ppl_traslado['mayor']['Nombre'])):
        tree_traslado.insert('', 'end', values=(
            'Mayor',
            registro_ppl_traslado['mayor']['Cedula'][i],
            registro_ppl_traslado['mayor']['Nombre'][i],
            registro_ppl_traslado['mayor']['Fecha de Ingreso'][i],
            registro_ppl_traslado['mayor']['Estado de Salud'][i],
            registro_ppl_traslado['mayor']['Comportamiento'][i],
            registro_ppl_traslado['mayor']['Delito'][i]
        ))

    # Agregar datos de traslado menores
    for i in range(len(registro_ppl_traslado['menor']['Nombre'])):
        tree_traslado.insert('', 'end', values=(
            'Menor',
            registro_ppl_traslado['menor']['Tarjeta identidad'][i],
            registro_ppl_traslado['menor']['Nombre'][i],
            registro_ppl_traslado['menor']['Fecha de Ingreso'][i],
            registro_ppl_traslado['menor']['Estado de Salud'][i],
            '',
            registro_ppl_traslado['menor']['Delito'][i]
        ))

    tree_traslado.pack(expand=True, fill='both', padx=10, pady=10)

    # Frame para botones
    frame_botones = Frame(ventana_visualizacion, bg='#f0f0f0')
    frame_botones.pack(fill='x', padx=20, pady=10)

    # Botón para cerrar
    btn_cerrar = Button(frame_botones, text="Cerrar", 
                       command=ventana_visualizacion.destroy,
                       font=('Arial', 10, 'bold'),
                       bg='#95a5a6', fg='white',
                       padx=20, pady=5)
    btn_cerrar.pack(side='right')

# Función para guardar los datos usando pandas
def guardar_datos(delitos_frecuentes, registro_ppl, registro_encargados, cantppl_registrados, registro_ppl_traslado):
    try:
        archivo_excel = "GestorPPL.xlsx"
        
        # Verificar si el archivo existe
        archivo_existe = os.path.exists(archivo_excel)
        
        # Crear diccionario para almacenar todos los DataFrames
        dataframes = {}
        
        # 1. Hoja Minuta (Encargados)
        if len(registro_encargados['suboficial']['Nombre']) > 0 or len(registro_encargados['oficial']['Nombre']) > 0:
            datos_minuta = []
            
            # Agregar oficiales
            for i in range(len(registro_encargados['oficial']['Nombre'])):
                datos_minuta.append({
                    'Rango': registro_encargados['oficial']['Rango'][i],
                    'Placa': registro_encargados['oficial']['Placa'][i],
                    'Nombre': registro_encargados['oficial']['Nombre'][i],
                    'Fecha_entrada': registro_encargados['oficial']['Fecha entrada'][i],
                    'Turno': registro_encargados['oficial']['Turno'][i]
                })
            
            # Agregar suboficiales
            for i in range(len(registro_encargados['suboficial']['Nombre'])):
                datos_minuta.append({
                    'Rango': registro_encargados['suboficial']['Rango'][i],
                    'Placa': registro_encargados['suboficial']['Placa'][i],
                    'Nombre': registro_encargados['suboficial']['Nombre'][i],
                    'Fecha_entrada': registro_encargados['suboficial']['Fecha entrada'][i],
                    'Turno': registro_encargados['suboficial']['Turno'][i]
                })
            
            dataframes['Minuta'] = pd.DataFrame(datos_minuta)
        
        # 2. Hoja Registro_PPL_mayores
        if len(registro_ppl['mayor']['Nombre']) > 0:
            datos_mayores = []
            for i in range(len(registro_ppl['mayor']['Nombre'])):
                datos_mayores.append({
                    'Cedula': registro_ppl['mayor']['Cedula'][i],
                    'Nombre': registro_ppl['mayor']['Nombre'][i],
                    'Fecha_Ingreso': registro_ppl['mayor']['Fecha de Ingreso'][i],
                    'Comportamiento': registro_ppl['mayor']['Comportamiento'][i],
                    'Estado_Salud': registro_ppl['mayor']['Estado de Salud'][i],
                    'Delito': registro_ppl['mayor']['Delito'][i]
                })
            dataframes['Registro_PPL_mayores'] = pd.DataFrame(datos_mayores)
        
        # 3. Hoja Registro_PPL_menores
        if len(registro_ppl['menor']['Nombre']) > 0:
            datos_menores = []
            for i in range(len(registro_ppl['menor']['Nombre'])):
                datos_menores.append({
                    'Tarjeta_identidad': registro_ppl['menor']['Tarjeta identidad'][i],
                    'Nombre': registro_ppl['menor']['Nombre'][i],
                    'Fecha_Ingreso': registro_ppl['menor']['Fecha de Ingreso'][i],
                    'Estado_Salud': registro_ppl['menor']['Estado de Salud'][i],
                    'Delito': registro_ppl['menor']['Delito'][i]
                })
            dataframes['Registro_PPL_menores'] = pd.DataFrame(datos_menores)
        
        # 4. Hoja PPL_traslado
        datos_traslado = []
        
        # Agregar mayores para traslado
        for i in range(len(registro_ppl_traslado['mayor']['Nombre'])):
            datos_traslado.append({
                'Tipo': 'Mayor',
                'Identificacion': registro_ppl_traslado['mayor']['Cedula'][i],
                'Nombre': registro_ppl_traslado['mayor']['Nombre'][i],
                'Fecha_Ingreso': registro_ppl_traslado['mayor']['Fecha de Ingreso'][i],
                'Comportamiento': registro_ppl_traslado['mayor']['Comportamiento'][i],
                'Estado_Salud': registro_ppl_traslado['mayor']['Estado de Salud'][i],
                'Delito': registro_ppl_traslado['mayor']['Delito'][i]
            })
        
        # Agregar menores para traslado
        for i in range(len(registro_ppl_traslado['menor']['Nombre'])):
            datos_traslado.append({
                'Tipo': 'Menor',
                'Identificacion': registro_ppl_traslado['menor']['Tarjeta identidad'][i],
                'Nombre': registro_ppl_traslado['menor']['Nombre'][i],
                'Fecha_Ingreso': registro_ppl_traslado['menor']['Fecha de Ingreso'][i],
                'Comportamiento': '',
                'Estado_Salud': registro_ppl_traslado['menor']['Estado de Salud'][i],
                'Delito': registro_ppl_traslado['menor']['Delito'][i]
            })
        
        if datos_traslado:
            dataframes['PPL_traslado'] = pd.DataFrame(datos_traslado)
        
        # 5. Hoja Estadistica
        if delitos_frecuentes:
            frecuencia_delitos = Counter(delitos_frecuentes)
            datos_estadistica = []
            for delito, frecuencia in frecuencia_delitos.items():
                datos_estadistica.append({
                    'Delito': delito,
                    'Frecuencia': frecuencia,
                    'Total_PPL': cantppl_registrados
                })
            dataframes['Estadistica'] = pd.DataFrame(datos_estadistica)
        
        # Guardar o actualizar el archivo Excel
        if archivo_existe:
            # Si el archivo existe, leer las hojas existentes y agregar nuevos datos
            with pd.ExcelWriter(archivo_excel, mode='a', if_sheet_exists='overlay') as writer:
                for nombre_hoja, df in dataframes.items():
                    if nombre_hoja in writer.sheets:
                        # Leer datos existentes
                        df_existente = pd.read_excel(archivo_excel, sheet_name=nombre_hoja)
                        # Concatenar con nuevos datos
                        df_completo = pd.concat([df_existente, df], ignore_index=True)
                        # Guardar desde la fila 2 (índice 1) para preservar encabezados
                        df_completo.to_excel(writer, sheet_name=nombre_hoja, index=False, startrow=0)
                    else:
                        # Si la hoja no existe, crear nueva
                        df.to_excel(writer, sheet_name=nombre_hoja, index=False)
        else:
            # Si el archivo no existe, crear nuevo con todas las hojas
            with pd.ExcelWriter(archivo_excel, engine='openpyxl') as writer:
                for nombre_hoja, df in dataframes.items():
                    df.to_excel(writer, sheet_name=nombre_hoja, index=False)
        
        messagebox.showinfo("Éxito", "Datos guardados exitosamente en GestorPPL.xlsx")
        
    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error al guardar los datos: {e}")

# Crear la ventana principal
root = tk.Tk()
root.title("Sistema de Gestión de PPL - Policía Nacional")
root.geometry("800x600")
root.configure(bg='#f0f0f0')

# Configurar estilo para los botones
style = ttk.Style()
style.configure('TButton', font=('Arial', 10, 'bold'), padding=10)

# Título principal
titulo_principal = tk.Label(root, text="SISTEMA DE GESTIÓN DE PPL", 
                           font=('Arial', 16, 'bold'), 
                           bg='#f0f0f0', 
                           fg='#2c3e50')
titulo_principal.pack(pady=20)

# Frame principal para organizar las secciones
frame_principal = tk.Frame(root, bg='#f0f0f0')
frame_principal.pack(expand=True, fill='both', padx=20, pady=10)

# Sección 1: Registro de Personal
seccion_personal = tk.LabelFrame(frame_principal, text="REGISTRO DE PERSONAL", 
                                font=('Arial', 12, 'bold'), 
                                bg='#f0f0f0', 
                                fg='#34495e',
                                padx=10, pady=10)
seccion_personal.pack(fill='x', pady=(0, 15))

frame_personal = tk.Frame(seccion_personal, bg='#f0f0f0')
frame_personal.pack(fill='x')

btn_registrar_suboficial = ttk.Button(frame_personal, text="Registrar Suboficial", 
                                     command=mostrar_ventana_suboficial,
                                     style='TButton')
btn_registrar_suboficial.pack(side='left', padx=(0, 10))

btn_registrar_oficial = ttk.Button(frame_personal, text="Registrar Oficial", 
                                   command=lambda: mostrar_ventana_oficial() if btn_registrar_suboficial['state'] == DISABLED else None,
                                   style='TButton')
btn_registrar_oficial.pack(side='left')

# Sección 2: Gestión de PPL
seccion_ppl = tk.LabelFrame(frame_principal, text="GESTIÓN DE PPL", 
                           font=('Arial', 12, 'bold'), 
                           bg='#f0f0f0', 
                           fg='#34495e',
                           padx=10, pady=10)
seccion_ppl.pack(fill='x', pady=(0, 15))

frame_ppl = tk.Frame(seccion_ppl, bg='#f0f0f0')
frame_ppl.pack(fill='x')

btn_registrar_ppl = ttk.Button(frame_ppl, text="Registrar PPL", 
                              command=lambda: abrir_registro_ppl(capacidad_ppls),
                              style='TButton')
btn_registrar_ppl.pack(side='left', padx=(0, 10))

btn_generar_reporte = ttk.Button(frame_ppl, text="Generar Reporte", 
                                 command=generar_reporte_ppl,
                                 style='TButton')
btn_generar_reporte.pack(side='left', padx=(0, 10))

btn_estadisticas = ttk.Button(frame_ppl, text="Estadísticas de Delitos", 
                              command=mostrar_estadisticas_delitos,
                              style='TButton')
btn_estadisticas.pack(side='left')

# Sección 3: Gestión de Datos
seccion_datos = tk.LabelFrame(frame_principal, text="GESTIÓN DE DATOS", 
                             font=('Arial', 12, 'bold'), 
                             bg='#f0f0f0', 
                             fg='#34495e',
                             padx=10, pady=10)
seccion_datos.pack(fill='x', pady=(0, 15))

frame_datos = tk.Frame(seccion_datos, bg='#f0f0f0')
frame_datos.pack(fill='x')

btn_importar_datos = ttk.Button(frame_datos, text="Importar Datos Excel", 
                                command=importar_datos_excel,
                                style='TButton')
btn_importar_datos.pack(side='left', padx=(0, 10))

btn_visualizar_datos = ttk.Button(frame_datos, text="Visualizar Datos", 
                                  command=visualizar_datos_importados,
                                  style='TButton')
btn_visualizar_datos.pack(side='left', padx=(0, 10))

btn_guardar_datos = ttk.Button(frame_datos, text="Guardar Datos en Excel", 
                               command=lambda: guardar_datos([], registro_ppl, registro_encargados, cantppl_registrados, registro_ppl_traslado),
                               style='TButton')
btn_guardar_datos.pack(side='left')

# Frame para información del sistema
frame_info = tk.Frame(root, bg='#f0f0f0')
frame_info.pack(fill='x', padx=20, pady=(0, 20))

# Información del sistema
info_sistema = tk.Label(frame_info, text="Sistema desarrollado para la gestión eficiente de Personas Privadas de la Libertad", 
                        font=('Arial', 9, 'italic'), 
                        bg='#f0f0f0', 
                        fg='#7f8c8d')
info_sistema.pack()

# Información de capacidad (se actualizará dinámicamente)
info_capacidad = tk.Label(frame_info, text="Capacidad máxima: No establecida", 
                          font=('Arial', 9), 
                          bg='#f0f0f0', 
                          fg='#e74c3c')
info_capacidad.pack()

# Función para actualizar la información de capacidad
def actualizar_info_capacidad():
    if capacidad_ppls > 0:
        info_capacidad.config(text=f"Capacidad máxima: {capacidad_ppls} PPL", fg='#27ae60')
    else:
        info_capacidad.config(text="Capacidad máxima: No establecida", fg='#e74c3c')

# Modificar la función registrar_datos_encargados_oficial para actualizar la info
def registrar_datos_encargados_oficial_mejorado(rango, placa, nombre, fecha_entrada, turno, capacidad_maxima, estado_infraestructura):
    global capacidad_ppls, estado_infra
    registro_encargados['oficial']['Rango'].append(rango)
    registro_encargados['oficial']['Placa'].append(placa)
    registro_encargados['oficial']['Nombre'].append(nombre)
    registro_encargados['oficial']['Fecha entrada'].append(fecha_entrada)
    registro_encargados['oficial']['Turno'].append(turno)
    capacidad_ppls = int(capacidad_maxima)
    estado_infra = estado_infraestructura
    btn_registrar_oficial.config(state=DISABLED)
    actualizar_info_capacidad()  # Actualizar la información de capacidad

# Reemplazar la función original
registrar_datos_encargados_oficial = registrar_datos_encargados_oficial_mejorado

# Iniciar la aplicación
root.mainloop()