
import sys
import os
from datetime import datetime
import pandas as pd
from collections import Counter
import matplotlib.pyplot as plt
import random
import matplotlib.patches as patches
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

# PyQt5 imports
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QGridLayout, QLabel, QPushButton, QLineEdit, QComboBox, 
                             QTextEdit, QTableWidget, QTableWidgetItem, QTabWidget,
                             QGroupBox, QMessageBox, QFileDialog, QDialog, QDialogButtonBox,
                             QFormLayout, QFrame, QSplitter, QScrollArea, QProgressBar)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QFont, QIcon, QPalette, QColor

# Lista de delitos
delitos_colombia = [
    "Homicidio", "Robo", "Tráfico de drogas", "Secuestro", "Extorsión", "Fraude",
    "Violación", "Acoso sexual", "Lavado de dinero", "Contrabando", "Terrorismo",
    "Delitos cibernéticos", "Corrupción", "Hurto", "Violencia intrafamiliar",
    "Lesiones personales", "Porte ilegal de armas", "Abuso de autoridad", "Desfalco",
    "Uso indebido de información privilegiada", "Delitos ambientales", "Asociación para delinquir",
    "Delito de lesa humanidad", "Usurpación", "Delito de fuga", "Delito de incendio", "Receptación"
]

# Datos usados para fines estadísticos
cantppl_registrados = 0
delitos_frecuentes = []

#Pasar a data frame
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

# Registro de las personas encargadas de los PPL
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
########################################################
capacidad_ppls = 0
#vectores sueltos los convierto en np.array
def determinar_turno():
    hora_actual = datetime.now().hour
    if 21 <= hora_actual < 6:
        return "Primer turno"
    elif 6 <= hora_actual < 13:
        return "Segundo turno"
    elif 13 <= hora_actual < 21:
        return "Tercer turno"

class DarkModernStyle:
    """Clase para aplicar un estilo oscuro y moderno a la aplicación, inspirado en temas de GitHub."""
    
    @staticmethod
    def get_main_style():
        return """
        /* ------------------- General ------------------- */
        QWidget {
            background-color: #2c3e50; /* Azul oscuro/grisáceo */
            color: #ecf0f1; /* Texto claro */
            font-family: 'Segoe UI', Arial, sans-serif;
        }

        /* ------------------- Main Window ------------------- */
        QMainWindow {
            background-color: #2c3e50;
        }

        /* ------------------- GroupBox ------------------- */
        QGroupBox {
            font-weight: bold;
            font-size: 14px;
            color: #1abc9c; /* Turquesa como acento */
            border: 1px solid #34495e;
            border-radius: 8px;
            margin-top: 10px;
            padding-top: 20px;
        }
        
        QGroupBox::title {
            subcontrol-origin: margin;
            subcontrol-position: top left;
            left: 10px;
            padding: 0 5px 0 5px;
            background-color: #34495e;
            border-radius: 4px;
        }

        /* ------------------- Botones ------------------- */
        QPushButton {
            background-color: #3498db;
            color: white;
            border: none;
            padding: 12px 24px;
            border-radius: 6px;
            font-weight: bold;
            font-size: 12px;
        }
        
        QPushButton:hover {
            background-color: #2980b9;
        }

        QPushButton:pressed {
            background-color: #21618c;
        }

        QPushButton:disabled {
            background-color: #7f8c8d;
            color: #bdc3c7;
        }

        /* ------------------- Entradas de Texto y ComboBox ------------------- */
        QLineEdit, QComboBox {
            padding: 10px;
            border: 1px solid #34495e;
            border-radius: 4px;
            font-size: 12px;
            background-color: #34495e;
            color: #ecf0f1;
        }

        QLineEdit:focus, QComboBox:focus {
            border-color: #1abc9c;
        }

        QComboBox::drop-down {
            border: none;
        }

        /* ------------------- Etiquetas ------------------- */
        QLabel {
            color: #ecf0f1;
            font-size: 12px;
        }

        /* ------------------- Área de Texto ------------------- */
        QTextEdit {
            border: 1px solid #34495e;
            border-radius: 4px;
            background-color: #34495e;
            color: #ecf0f1;
        }

        /* ------------------- Tabla ------------------- */
        QTableWidget {
            background-color: #34495e;
            border: 1px solid #4a627a;
            gridline-color: #4a627a;
        }

        QTableWidget::item {
            padding: 10px;
            background-color: #34495e;
        }

        QTableWidget::item:selected {
            background-color: #1abc9c;
            color: #2c3e50;
        }

        QHeaderView::section {
            background-color: #2c3e50;
            color: #1abc9c;
            padding: 8px;
            border: 1px solid #4a627a;
            font-weight: bold;
        }

        /* ------------------- Pestañas ------------------- */
        QTabWidget::pane {
            border: 1px solid #34495e;
            border-radius: 4px;
        }
        
        QTabBar::tab {
            background-color: #2c3e50;
            color: #bdc3c7;
            padding: 10px 20px;
            margin-right: 2px;
            border-top-left-radius: 4px;
            border-top-right-radius: 4px;
            border: 1px solid #34495e;
            border-bottom: none;
        }
        
        QTabBar::tab:selected {
            background-color: #3498db;
            color: white;
        }
        """

class VentanaSuboficial(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_window = parent
        self.setWindowTitle("Registro de Suboficial")
        self.setFixedSize(500, 500)
        self.setModal(True)
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Título
        titulo = QLabel("REGISTRO DE SUBOFICIAL")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setFont(QFont("Arial", 14, QFont.Bold))
        titulo.setStyleSheet("color: #2c3e50; margin: 20px;")
        layout.addWidget(titulo)
        
        # Información automática
        fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        turno_actual = determinar_turno()
        
        info_layout = QFormLayout()
        info_layout.addRow("Fecha de Entrada:", QLabel(fecha_actual))
        info_layout.addRow("Turno:", QLabel(turno_actual))
        
        info_group = QGroupBox("Información Automática")
        info_group.setLayout(info_layout)
        layout.addWidget(info_group)
        
        # Campos de entrada
        form_layout = QFormLayout()
        
        self.rango_combo = QComboBox()
        self.rango_combo.addItems(['PT', 'SI', 'IT', 'IJ', 'SC', 'CM'])
        form_layout.addRow("Rango:", self.rango_combo)
        
        self.placa_edit = QLineEdit()
        form_layout.addRow("Placa:", self.placa_edit)
        
        self.nombre_edit = QLineEdit()
        form_layout.addRow("Nombres y Apellidos:", self.nombre_edit)
        
        form_group = QGroupBox("Datos del Suboficial")
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Botones
        button_layout = QHBoxLayout()
        
        self.btn_registrar = QPushButton("Registrar Suboficial")
        self.btn_registrar.clicked.connect(self.registrar_suboficial)
        self.btn_registrar.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                padding: 12px 24px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        
        self.btn_cancelar = QPushButton("Cancelar")
        self.btn_cancelar.clicked.connect(self.reject)
        self.btn_cancelar.setStyleSheet("""
            QPushButton {
                background-color: #95a5a6;
                color: white;
                padding: 12px 24px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #7f8c8d;
            }
        """)
        
        button_layout.addWidget(self.btn_registrar)
        button_layout.addWidget(self.btn_cancelar)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
        # Guardar datos para usar en registrar
        self.fecha_actual = fecha_actual
        self.turno_actual = turno_actual
        
    def registrar_suboficial(self):
        rango = self.rango_combo.currentText()
        placa = self.placa_edit.text().strip()
        nombre = self.nombre_edit.text().strip()
        
        if not all([rango, placa, nombre]):
            QMessageBox.warning(self, "Advertencia", "Por favor complete todos los campos.")
            return
            
        # Registrar datos
        registro_encargados['suboficial']['Rango'].append(rango)
        registro_encargados['suboficial']['Placa'].append(placa)
        registro_encargados['suboficial']['Nombre'].append(nombre)
        registro_encargados['suboficial']['Fecha entrada'].append(self.fecha_actual)
        registro_encargados['suboficial']['Turno'].append(self.turno_actual)
        
        # Desactivar botón en ventana principal
        if self.parent_window:
            self.parent_window.btn_registrar_suboficial.setEnabled(False)
        
        QMessageBox.information(self, "Éxito", "Suboficial registrado correctamente")
        self.accept()
        
        # Abrir ventana de oficial
        if self.parent_window:
            self.parent_window.mostrar_ventana_oficial()

class VentanaOficial(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_window = parent
        self.setWindowTitle("Registro de Oficial")
        self.setFixedSize(500, 600)
        self.setModal(True)
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Título
        titulo = QLabel("REGISTRO DE OFICIAL")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setFont(QFont("Arial", 14, QFont.Bold))
        titulo.setStyleSheet("color: #2c3e50; margin: 20px;")
        layout.addWidget(titulo)
        
        # Información automática
        fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        turno_actual = determinar_turno()
        
        info_layout = QFormLayout()
        info_layout.addRow("Fecha de Entrada:", QLabel(fecha_actual))
        info_layout.addRow("Turno:", QLabel(turno_actual))
        
        info_group = QGroupBox("Información Automática")
        info_group.setLayout(info_layout)
        layout.addWidget(info_group)
        
        # Campos de entrada
        form_layout = QFormLayout()
        
        self.rango_combo = QComboBox()
        self.rango_combo.addItems(['ST', 'TE', 'CT', 'MY', 'TC', 'CR', 'BG', 'MG', 'GE'])
        form_layout.addRow("Rango:", self.rango_combo)
        
        self.placa_edit = QLineEdit()
        form_layout.addRow("Placa:", self.placa_edit)
        
        self.nombre_edit = QLineEdit()
        form_layout.addRow("Nombres y Apellidos:", self.nombre_edit)
        
        self.capacidad_edit = QLineEdit()
        form_layout.addRow("Capacidad Máxima de PPLs:", self.capacidad_edit)
        
        self.estado_combo = QComboBox()
        self.estado_combo.addItems(["Bueno", "Regular", "Malo"])
        form_layout.addRow("Estado de la Infraestructura:", self.estado_combo)
        
        form_group = QGroupBox("Datos del Oficial")
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Botones
        button_layout = QHBoxLayout()
        
        self.btn_registrar = QPushButton("Registrar Oficial")
        self.btn_registrar.clicked.connect(self.registrar_oficial)
        self.btn_registrar.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                padding: 12px 24px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #229954;
            }
        """)
        
        self.btn_guardar = QPushButton("Guardar Datos")
        self.btn_guardar.clicked.connect(self.guardar_datos)
        self.btn_guardar.setStyleSheet("""
            QPushButton {
                background-color: #e67e22;
                color: white;
                padding: 12px 24px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #d35400;
            }
        """)
        
        self.btn_cancelar = QPushButton("Cancelar")
        self.btn_cancelar.clicked.connect(self.reject)
        self.btn_cancelar.setStyleSheet("""
            QPushButton {
                background-color: #95a5a6;
                color: white;
                padding: 12px 24px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #7f8c8d;
            }
        """)
        
        button_layout.addWidget(self.btn_registrar)
        button_layout.addWidget(self.btn_guardar)
        button_layout.addWidget(self.btn_cancelar)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
        # Guardar datos para usar en registrar
        self.fecha_actual = fecha_actual
        self.turno_actual = turno_actual
        
    def registrar_oficial(self):
        rango = self.rango_combo.currentText()
        placa = self.placa_edit.text().strip()
        nombre = self.nombre_edit.text().strip()
        capacidad_maxima = self.capacidad_edit.text().strip()
        estado_infraestructura = self.estado_combo.currentText()
        
        if not all([rango, placa, nombre, capacidad_maxima, estado_infraestructura]):
            QMessageBox.warning(self, "Advertencia", "Por favor complete todos los campos.")
            return
            
        try:
            int(capacidad_maxima)
        except ValueError:
            QMessageBox.critical(self, "Error", "La capacidad debe ser un número válido")
            return
            
        # Registrar datos
        global capacidad_ppls
        registro_encargados['oficial']['Rango'].append(rango)
        registro_encargados['oficial']['Placa'].append(placa)
        registro_encargados['oficial']['Nombre'].append(nombre)
        registro_encargados['oficial']['Fecha entrada'].append(self.fecha_actual)
        registro_encargados['oficial']['Turno'].append(self.turno_actual)
        capacidad_ppls = int(capacidad_maxima)
        
        # Desactivar botón en ventana principal
        if self.parent_window:
            self.parent_window.btn_registrar_oficial.setEnabled(False)
            self.parent_window.actualizar_info_capacidad()
        
        QMessageBox.information(self, "Éxito", "Oficial registrado correctamente")
        self.accept()
        
    def guardar_datos(self):
        if self.parent_window:
            self.parent_window.guardar_datos()

class VentanaRegistroPPL(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_window = parent
        self.setWindowTitle("Registro de PPL")
        self.setFixedSize(600, 700)
        self.setModal(True)
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Título
        titulo = QLabel("REGISTRO DE PERSONA PRIVADA DE LA LIBERTAD")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setFont(QFont("Arial", 14, QFont.Bold))
        titulo.setStyleSheet("color: #2c3e50; margin: 20px;")
        layout.addWidget(titulo)
        
        # Información automática
        fecha_ingreso = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        
        info_layout = QFormLayout()
        info_layout.addRow("Fecha de Ingreso:", QLabel(fecha_ingreso))
        
        info_group = QGroupBox("Información Automática")
        info_group.setLayout(info_layout)
        layout.addWidget(info_group)
        
        # Campos de entrada
        form_layout = QFormLayout()
        
        self.nombre_edit = QLineEdit()
        form_layout.addRow("Nombre Completo:", self.nombre_edit)
        
        self.identificacion_edit = QLineEdit()
        form_layout.addRow("Identificación:", self.identificacion_edit)
        
        self.edad_combo = QComboBox()
        self.edad_combo.addItems(["Sí", "No"])
        form_layout.addRow("¿Es mayor de edad?:", self.edad_combo)
        
        self.estado_salud_combo = QComboBox()
        self.estado_salud_combo.addItems(["Bueno", "Requiere Atención"])
        form_layout.addRow("Estado de Salud:", self.estado_salud_combo)
        
        self.comportamiento_combo = QComboBox()
        self.comportamiento_combo.addItems(["Bueno", "Malo"])
        form_layout.addRow("Comportamiento:", self.comportamiento_combo)
        
        self.delito_combo = QComboBox()
        self.delito_combo.addItems(delitos_colombia)
        form_layout.addRow("Delito:", self.delito_combo)
        
        form_group = QGroupBox("Datos del PPL")
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Botones
        button_layout = QHBoxLayout()
        
        self.btn_registrar = QPushButton("Registrar PPL")
        self.btn_registrar.clicked.connect(self.registrar_ppl)
        self.btn_registrar.setStyleSheet("""
            QPushButton {
                background-color: #8e44ad;
                color: white;
                padding: 12px 24px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #7d3c98;
            }
        """)
        
        self.btn_cancelar = QPushButton("Cancelar")
        self.btn_cancelar.clicked.connect(self.reject)
        self.btn_cancelar.setStyleSheet("""
            QPushButton {
                background-color: #95a5a6;
                color: white;
                padding: 12px 24px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #7f8c8d;
            }
        """)
        
        button_layout.addWidget(self.btn_registrar)
        button_layout.addWidget(self.btn_cancelar)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
        # Guardar datos para usar en registrar
        self.fecha_ingreso = fecha_ingreso
        
    def registrar_ppl(self):
        global cantppl_registrados
        
        nombre = self.nombre_edit.text().strip()
        identificacion = self.identificacion_edit.text().strip()
        estado_salud = self.estado_salud_combo.currentText()
        comportamiento = self.comportamiento_combo.currentText()
        tipo_delito = self.delito_combo.currentText()
        preguntar_edad = self.edad_combo.currentText()
        
        if not all([nombre, identificacion, estado_salud, comportamiento, tipo_delito, preguntar_edad]):
            QMessageBox.warning(self, "Advertencia", "Por favor complete todos los campos.")
            return

        if preguntar_edad == "No":
            if cantppl_registrados < capacidad_ppls:
                registro_ppl['menor']['Nombre'].append(nombre)
                registro_ppl['menor']['Tarjeta identidad'].append(identificacion)
                registro_ppl['menor']['Fecha de Ingreso'].append(self.fecha_ingreso)
                registro_ppl['menor']['Estado de Salud'].append(estado_salud)
                registro_ppl['menor']['Delito'].append(tipo_delito)
            else:
                registro_ppl_traslado['menor']['Nombre'].append(nombre)
                registro_ppl_traslado['menor']['Tarjeta identidad'].append(identificacion)
                registro_ppl_traslado['menor']['Fecha de Ingreso'].append(self.fecha_ingreso)
                registro_ppl_traslado['menor']['Estado de Salud'].append(estado_salud)
                registro_ppl_traslado['menor']['Delito'].append(tipo_delito)
        else:
            if cantppl_registrados < capacidad_ppls:
                registro_ppl['mayor']['Nombre'].append(nombre)
                registro_ppl['mayor']['Cedula'].append(identificacion)
                registro_ppl['mayor']['Fecha de Ingreso'].append(self.fecha_ingreso)
                registro_ppl['mayor']['Estado de Salud'].append(estado_salud)
                registro_ppl['mayor']['Comportamiento'].append(comportamiento)
                registro_ppl['mayor']['Delito'].append(tipo_delito)
            else:
                registro_ppl_traslado['mayor']['Nombre'].append(nombre)
                registro_ppl_traslado['mayor']['Cedula'].append(identificacion)
                registro_ppl_traslado['mayor']['Fecha de Ingreso'].append(self.fecha_ingreso)
                registro_ppl_traslado['mayor']['Estado de Salud'].append(estado_salud)
                registro_ppl_traslado['mayor']['Comportamiento'].append(comportamiento)
                registro_ppl_traslado['mayor']['Delito'].append(tipo_delito)

        cantppl_registrados += 1
        QMessageBox.information(self, "Registro exitoso", "El PPL ha sido registrado con éxito.")
        self.accept()

class VentanaReporte(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Reporte General de PPL")
        self.setFixedSize(800, 600)
        self.setModal(True)
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Título
        titulo = QLabel("REPORTE GENERAL DE PPL")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setFont(QFont("Arial", 14, QFont.Bold))
        titulo.setStyleSheet("color: #2c3e50; margin: 20px;")
        layout.addWidget(titulo)
        
        # Información del reporte
        info_reporte = QLabel(f"Reporte generado el: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        info_reporte.setStyleSheet("color: #7f8c8d; font-style: italic; margin-bottom: 10px;")
        layout.addWidget(info_reporte)
        
        # Área de texto
        self.text_reporte = QTextEdit()
        self.text_reporte.setReadOnly(True)
        self.text_reporte.setFont(QFont("Consolas", 10))
        layout.addWidget(self.text_reporte)
        
        # Botón para cerrar
        self.btn_cerrar = QPushButton("Cerrar")
        self.btn_cerrar.clicked.connect(self.accept)
        self.btn_cerrar.setStyleSheet("""
            QPushButton {
                background-color: #95a5a6;
                color: white;
                padding: 10px 20px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #7f8c8d;
            }
        """)
        layout.addWidget(self.btn_cerrar)
        
        self.setLayout(layout)
        self.generar_reporte()
        
    def generar_reporte(self):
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

        self.text_reporte.setPlainText(reporte)

class VentanaEstadisticas(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Estadísticas de Delitos")
        self.setFixedSize(900, 700)
        self.setModal(True)
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Título
        titulo = QLabel("ESTADÍSTICAS DE DELITOS")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setFont(QFont("Arial", 14, QFont.Bold))
        titulo.setStyleSheet("color: #2c3e50; margin: 20px;")
        layout.addWidget(titulo)
        
        # Información del reporte
        info_estadisticas = QLabel(f"Estadísticas generadas el: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        info_estadisticas.setStyleSheet("color: #7f8c8d; font-style: italic; margin-bottom: 10px;")
        layout.addWidget(info_estadisticas)
        
        # Crear widget de pestañas
        tab_widget = QTabWidget()
        
        # Pestaña 1: Estadísticas de texto
        tab_texto = QWidget()
        layout_tab_texto = QVBoxLayout()
        
        self.text_estadisticas = QTextEdit()
        self.text_estadisticas.setReadOnly(True)
        self.text_estadisticas.setFont(QFont("Consolas", 11))
        layout_tab_texto.addWidget(self.text_estadisticas)
        
        tab_texto.setLayout(layout_tab_texto)
        tab_widget.addTab(tab_texto, "📊 Estadísticas")
        
        # Pestaña 2: Gráfica de pastel
        tab_grafica = QWidget()
        layout_tab_grafica = QVBoxLayout()
        
        # Crear figura de matplotlib
        self.figure = Figure(figsize=(8, 6))
        self.canvas = FigureCanvas(self.figure)
        layout_tab_grafica.addWidget(self.canvas)
        
        tab_grafica.setLayout(layout_tab_grafica)
        tab_widget.addTab(tab_grafica, "🥧 Gráfica de Pastel")
        
        layout.addWidget(tab_widget)
        
        # Botones
        button_layout = QHBoxLayout()
        
        self.btn_guardar_excel = QPushButton("Guardar en Excel")
        self.btn_guardar_excel.clicked.connect(self.guardar_estadisticas_excel)
        self.btn_guardar_excel.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                padding: 10px 20px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #229954;
            }
        """)
        
        self.btn_cerrar = QPushButton("Cerrar")
        self.btn_cerrar.clicked.connect(self.accept)
        self.btn_cerrar.setStyleSheet("""
            QPushButton {
                background-color: #95a5a6;
                color: white;
                padding: 10px 20px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #7f8c8d;
            }
        """)
        
        button_layout.addWidget(self.btn_guardar_excel)
        button_layout.addWidget(self.btn_cerrar)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        self.generar_estadisticas()
        
    def generar_estadisticas(self):
        # Contar delitos registrados en ambos grupos (mayores y menores)
        delitos = registro_ppl['mayor']['Delito'] + registro_ppl['menor']['Delito']
        if not delitos:
            self.text_estadisticas.setPlainText("No hay delitos registrados para mostrar estadísticas.")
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

        self.text_estadisticas.setPlainText(reporte_delitos)
        
        # Generar gráfica de pastel
        self.generar_grafica_pastel(delitos_ordenados)
    
    def generar_grafica_pastel(self, delitos_ordenados):
        """Generar gráfica de pastel de los delitos más cometidos"""
        self.figure.clear()
        
        if not delitos_ordenados:
            ax = self.figure.add_subplot(111)
            ax.text(0.5, 0.5, 'No hay datos para mostrar', 
                   horizontalalignment='center', verticalalignment='center',
                   transform=ax.transAxes, fontsize=14)
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis('off')
            self.canvas.draw()
            return
        
        # Preparar datos para la gráfica
        labels = [delito for delito, _ in delitos_ordenados]
        sizes = [cantidad for _, cantidad in delitos_ordenados]
        
        # Colores para la gráfica
        colors = plt.cm.Set3(range(len(labels)))
        
        # Crear gráfica de pastel
        ax = self.figure.add_subplot(111)
        wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%', 
                                         colors=colors, startangle=90)
        
        # Personalizar la gráfica
        ax.set_title('Distribución de Delitos Cometidos', fontsize=14, fontweight='bold')
        
        # Mejorar la legibilidad de los textos
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        # Asegurar que la gráfica sea circular
        ax.axis('equal')
        
        # Actualizar el canvas
        self.canvas.draw()
    
    def guardar_estadisticas_excel(self):
        """Guardar estadísticas en Excel con gráfica"""
        try:
            # Contar delitos registrados
            delitos = registro_ppl['mayor']['Delito'] + registro_ppl['menor']['Delito']
            if not delitos:
                QMessageBox.warning(self, "Advertencia", "No hay delitos registrados para guardar.")
                return
            
            conteo_delitos = Counter(delitos)
            delitos_ordenados = sorted(conteo_delitos.items(), key=lambda x: x[1], reverse=True)
            
            # Crear DataFrame con estadísticas
            datos_estadistica = []
            for delito, cantidad in delitos_ordenados:
                porcentaje = (cantidad / len(delitos)) * 100
                datos_estadistica.append({
                    'Delito': delito,
                    'Cantidad': cantidad,
                    'Porcentaje': f"{porcentaje:.1f}%"
                })
            
            df_estadistica = pd.DataFrame(datos_estadistica)
            
            # Guardar en Excel
            archivo_excel = "Estadisticas_Delitos.xlsx"
            with pd.ExcelWriter(archivo_excel, engine='openpyxl') as writer:
                df_estadistica.to_excel(writer, sheet_name='Estadistica', index=False)
            
            QMessageBox.information(self, "Éxito", f"Estadísticas guardadas en {archivo_excel}")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al guardar las estadísticas:\n{str(e)}")

class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sistema de Gestión de PPL - Policía Nacional")
        self.setGeometry(100, 100, 900, 700)
        self.init_ui()
        
    def init_ui(self):
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)
        
        # Título principal
        titulo_principal = QLabel("SISTEMA DE GESTIÓN DE PPL")
        titulo_principal.setAlignment(Qt.AlignCenter)
        titulo_principal.setFont(QFont("Arial", 18, QFont.Bold))
        titulo_principal.setStyleSheet("""
            color: #2c3e50;
            margin: 30px;
            padding: 20px;
            background-color: #ecf0f1;
            border-radius: 10px;
        """)
        main_layout.addWidget(titulo_principal)
        
        # Sección 1: Registro de Personal
        personal_group = QGroupBox("REGISTRO DE PERSONAL")
        personal_layout = QHBoxLayout()
        
        self.btn_registrar_suboficial = QPushButton("Registrar Suboficial")
        self.btn_registrar_suboficial.clicked.connect(self.mostrar_ventana_suboficial)
        
        self.btn_registrar_oficial = QPushButton("Registrar Oficial")
        self.btn_registrar_oficial.clicked.connect(self.mostrar_ventana_oficial)
        
        personal_layout.addWidget(self.btn_registrar_suboficial)
        personal_layout.addWidget(self.btn_registrar_oficial)
        personal_group.setLayout(personal_layout)
        main_layout.addWidget(personal_group)
        
        # Sección 2: Gestión de PPL
        ppl_group = QGroupBox("GESTIÓN DE PPL")
        ppl_layout = QHBoxLayout()
        
        self.btn_registrar_ppl = QPushButton("Registrar PPL")
        self.btn_registrar_ppl.clicked.connect(self.mostrar_ventana_ppl)
        
        self.btn_generar_reporte = QPushButton("Generar Reporte")
        self.btn_generar_reporte.clicked.connect(self.mostrar_ventana_reporte)
        
        self.btn_estadisticas = QPushButton("Estadísticas de Delitos")
        self.btn_estadisticas.clicked.connect(self.mostrar_ventana_estadisticas)
        
        ppl_layout.addWidget(self.btn_registrar_ppl)
        ppl_layout.addWidget(self.btn_generar_reporte)
        ppl_layout.addWidget(self.btn_estadisticas)
        ppl_group.setLayout(ppl_layout)
        main_layout.addWidget(ppl_group)
        
        # Sección 3: Gestión de Datos
        datos_group = QGroupBox("GESTIÓN DE DATOS")
        datos_layout = QHBoxLayout()
        
        self.btn_importar_datos = QPushButton("Importar Datos Excel")
        self.btn_importar_datos.clicked.connect(self.importar_datos_excel)
        
        self.btn_visualizar_datos = QPushButton("Visualizar Datos")
        self.btn_visualizar_datos.clicked.connect(self.visualizar_datos_importados)
        
        self.btn_guardar_datos = QPushButton("Guardar Datos en Excel")
        self.btn_guardar_datos.clicked.connect(self.guardar_datos)
        
        datos_layout.addWidget(self.btn_importar_datos)
        datos_layout.addWidget(self.btn_visualizar_datos)
        datos_layout.addWidget(self.btn_guardar_datos)
        datos_group.setLayout(datos_layout)
        main_layout.addWidget(datos_group)
        
        # Información del sistema
        info_frame = QFrame()
        info_layout = QVBoxLayout()
        
        self.info_sistema = QLabel("Sistema desarrollado para la gestión eficiente de Personas Privadas de la Libertad")
        self.info_sistema.setStyleSheet("color: #7f8c8d; font-style: italic; margin: 10px;")
        self.info_sistema.setAlignment(Qt.AlignCenter)
        
        self.info_capacidad = QLabel("Capacidad máxima: No establecida")
        self.info_capacidad.setStyleSheet("color: #e74c3c; margin: 5px;")
        self.info_capacidad.setAlignment(Qt.AlignCenter)
        
        info_layout.addWidget(self.info_sistema)
        info_layout.addWidget(self.info_capacidad)
        info_frame.setLayout(info_layout)
        main_layout.addWidget(info_frame)
        
        # Aplicar estilos
        self.setStyleSheet(DarkModernStyle.get_main_style())
        
    def mostrar_ventana_suboficial(self):
        ventana = VentanaSuboficial(self)
        ventana.exec_()
        
    def mostrar_ventana_oficial(self):
        ventana = VentanaOficial(self)
        ventana.exec_()
        
    def mostrar_ventana_ppl(self):
        ventana = VentanaRegistroPPL(self)
        ventana.exec_()
        
    def mostrar_ventana_reporte(self):
        ventana = VentanaReporte(self)
        ventana.exec_()
        
    def mostrar_ventana_estadisticas(self):
        ventana = VentanaEstadisticas(self)
        ventana.exec_()
        
    def actualizar_info_capacidad(self):
        if capacidad_ppls > 0:
            self.info_capacidad.setText(f"Capacidad máxima: {capacidad_ppls} PPL")
            self.info_capacidad.setStyleSheet("color: #27ae60; margin: 5px;")
        else:
            self.info_capacidad.setText("Capacidad máxima: No establecida")
            self.info_capacidad.setStyleSheet("color: #e74c3c; margin: 5px;")
    
    def importar_datos_excel(self):
        """Importar datos de archivos Excel existentes"""
        archivo_path, _ = QFileDialog.getOpenFileName(
            self,
            "Seleccionar archivo Excel",
            "",
            "Archivos Excel (*.xlsx *.xls);;Todos los archivos (*.*)"
        )
        
        if not archivo_path:
            return
        
        try:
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
            
            # Leer y procesar cada hoja del Excel
            try:
                # Hoja Minuta (Personal)
                df_minuta = pd.read_excel(archivo_path, sheet_name='Minuta')
                for _, row in df_minuta.iterrows():
                    if pd.notna(row.get('Rango')) and pd.notna(row.get('Nombre')):
                        # Determinar si es oficial o suboficial basado en el rango
                        rango = str(row['Rango']).lower()
                        if any(term in rango for term in ['teniente', 'capitan', 'mayor', 'coronel', 'general']):
                            # Es oficial
                            registro_encargados['oficial']['Rango'].append(str(row['Rango']))
                            registro_encargados['oficial']['Placa'].append(str(row.get('Placa', '')))
                            registro_encargados['oficial']['Nombre'].append(str(row['Nombre']))
                            registro_encargados['oficial']['Fecha entrada'].append(str(row.get('Fecha_entrada', '')))
                            registro_encargados['oficial']['Turno'].append(str(row.get('Turno', '')))
                        else:
                            # Es suboficial
                            registro_encargados['suboficial']['Rango'].append(str(row['Rango']))
                            registro_encargados['suboficial']['Placa'].append(str(row.get('Placa', '')))
                            registro_encargados['suboficial']['Nombre'].append(str(row['Nombre']))
                            registro_encargados['suboficial']['Fecha entrada'].append(str(row.get('Fecha_entrada', '')))
                            registro_encargados['suboficial']['Turno'].append(str(row.get('Turno', '')))
            except Exception as e:
                print(f"Error al leer hoja Minuta: {e}")
            
            try:
                # Hoja Registro_PPL_mayores
                df_mayores = pd.read_excel(archivo_path, sheet_name='Registro_PPL_mayores')
                for _, row in df_mayores.iterrows():
                    if pd.notna(row.get('Nombre')) and pd.notna(row.get('Cedula')):
                        registro_ppl['mayor']['Cedula'].append(str(row['Cedula']))
                        registro_ppl['mayor']['Nombre'].append(str(row['Nombre']))
                        registro_ppl['mayor']['Fecha de Ingreso'].append(str(row.get('Fecha_Ingreso', '')))
                        registro_ppl['mayor']['Estado de Salud'].append(str(row.get('Estado_Salud', '')))
                        registro_ppl['mayor']['Comportamiento'].append(str(row.get('Comportamiento', '')))
                        registro_ppl['mayor']['Delito'].append(str(row.get('Delito', '')))
            except Exception as e:
                print(f"Error al leer hoja Registro_PPL_mayores: {e}")
            
            try:
                # Hoja Registro_PPL_menores
                df_menores = pd.read_excel(archivo_path, sheet_name='Registro_PPL_menores')
                for _, row in df_menores.iterrows():
                    if pd.notna(row.get('Nombre')) and pd.notna(row.get('Tarjeta_identidad')):
                        registro_ppl['menor']['Tarjeta identidad'].append(str(row['Tarjeta_identidad']))
                        registro_ppl['menor']['Nombre'].append(str(row['Nombre']))
                        registro_ppl['menor']['Fecha de Ingreso'].append(str(row.get('Fecha_Ingreso', '')))
                        registro_ppl['menor']['Estado de Salud'].append(str(row.get('Estado_Salud', '')))
                        registro_ppl['menor']['Delito'].append(str(row.get('Delito', '')))
            except Exception as e:
                print(f"Error al leer hoja Registro_PPL_menores: {e}")
            
            try:
                # Hoja PPL_traslado
                df_traslado = pd.read_excel(archivo_path, sheet_name='PPL_traslado')
                for _, row in df_traslado.iterrows():
                    if pd.notna(row.get('Nombre')) and pd.notna(row.get('Tipo')):
                        tipo = str(row['Tipo']).lower()
                        if 'mayor' in tipo:
                            registro_ppl_traslado['mayor']['Cedula'].append(str(row.get('Identificacion', '')))
                            registro_ppl_traslado['mayor']['Nombre'].append(str(row['Nombre']))
                            registro_ppl_traslado['mayor']['Fecha de Ingreso'].append(str(row.get('Fecha_Ingreso', '')))
                            registro_ppl_traslado['mayor']['Estado de Salud'].append(str(row.get('Estado_Salud', '')))
                            registro_ppl_traslado['mayor']['Comportamiento'].append(str(row.get('Comportamiento', '')))
                            registro_ppl_traslado['mayor']['Delito'].append(str(row.get('Delito', '')))
                        else:
                            registro_ppl_traslado['menor']['Tarjeta identidad'].append(str(row.get('Identificacion', '')))
                            registro_ppl_traslado['menor']['Nombre'].append(str(row['Nombre']))
                            registro_ppl_traslado['menor']['Fecha de Ingreso'].append(str(row.get('Fecha_Ingreso', '')))
                            registro_ppl_traslado['menor']['Estado de Salud'].append(str(row.get('Estado_Salud', '')))
                            registro_ppl_traslado['menor']['Delito'].append(str(row.get('Delito', '')))
            except Exception as e:
                print(f"Error al leer hoja PPL_traslado: {e}")
            
            # Actualizar contador global
            cantppl_registrados = len(registro_ppl['mayor']['Nombre']) + len(registro_ppl['menor']['Nombre'])
            
            # Actualizar información de capacidad si hay oficiales registrados
            if len(registro_encargados['oficial']['Nombre']) > 0:
                self.actualizar_info_capacidad()
            
            # Mostrar resumen de datos importados
            total_personal = len(registro_encargados['suboficial']['Nombre']) + len(registro_encargados['oficial']['Nombre'])
            total_ppl = len(registro_ppl['mayor']['Nombre']) + len(registro_ppl['menor']['Nombre'])
            total_traslado = len(registro_ppl_traslado['mayor']['Nombre']) + len(registro_ppl_traslado['menor']['Nombre'])
            
            mensaje = f"Datos importados correctamente desde:\n{os.path.basename(archivo_path)}\n\n"
            mensaje += f"Resumen:\n"
            mensaje += f"• Personal: {total_personal} registros\n"
            mensaje += f"• PPL registrados: {total_ppl} registros\n"
            mensaje += f"• PPL traslado: {total_traslado} registros"
            
            QMessageBox.information(self, "Éxito", mensaje)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al importar el archivo:\n{str(e)}")
        
    def visualizar_datos_importados(self):
        """Mostrar una vista detallada de todos los datos importados"""
        dialog = QDialog(self)
        dialog.setWindowTitle("Visualización de Datos")
        dialog.setFixedSize(1000, 700)
        dialog.setModal(True)
        
        layout = QVBoxLayout()
        
        # Título
        titulo = QLabel("VISUALIZACIÓN DE DATOS IMPORTADOS")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setFont(QFont("Arial", 14, QFont.Bold))
        titulo.setStyleSheet("color: #2c3e50; margin: 20px;")
        layout.addWidget(titulo)
        
        # Frame principal con notebook (pestañas)
        notebook = QTabWidget()
        
        # Pestaña 1: Personal
        personal_widget = QWidget()
        personal_layout = QVBoxLayout()
        
        # Crear tabla para personal
        table_personal = QTableWidget()
        table_personal.setColumnCount(5)
        table_personal.setHorizontalHeaderLabels(['Rango', 'Placa', 'Nombre', 'Fecha Entrada', 'Turno'])
        
        # Agregar datos de suboficiales y oficiales
        total_personal = len(registro_encargados['suboficial']['Nombre']) + len(registro_encargados['oficial']['Nombre'])
        table_personal.setRowCount(total_personal)
        
        row = 0
        # Agregar suboficiales
        for i in range(len(registro_encargados['suboficial']['Nombre'])):
            table_personal.setItem(row, 0, QTableWidgetItem(registro_encargados['suboficial']['Rango'][i]))
            table_personal.setItem(row, 1, QTableWidgetItem(registro_encargados['suboficial']['Placa'][i]))
            table_personal.setItem(row, 2, QTableWidgetItem(registro_encargados['suboficial']['Nombre'][i]))
            table_personal.setItem(row, 3, QTableWidgetItem(registro_encargados['suboficial']['Fecha entrada'][i]))
            table_personal.setItem(row, 4, QTableWidgetItem(registro_encargados['suboficial']['Turno'][i]))
            row += 1
        
        # Agregar oficiales
        for i in range(len(registro_encargados['oficial']['Nombre'])):
            table_personal.setItem(row, 0, QTableWidgetItem(registro_encargados['oficial']['Rango'][i]))
            table_personal.setItem(row, 1, QTableWidgetItem(registro_encargados['oficial']['Placa'][i]))
            table_personal.setItem(row, 2, QTableWidgetItem(registro_encargados['oficial']['Nombre'][i]))
            table_personal.setItem(row, 3, QTableWidgetItem(registro_encargados['oficial']['Fecha entrada'][i]))
            table_personal.setItem(row, 4, QTableWidgetItem(registro_encargados['oficial']['Turno'][i]))
            row += 1
        
        personal_layout.addWidget(table_personal)
        personal_widget.setLayout(personal_layout)
        notebook.addTab(personal_widget, "👮 Personal")
        
        # Pestaña 2: PPL Mayores
        mayores_widget = QWidget()
        mayores_layout = QVBoxLayout()
        
        table_mayores = QTableWidget()
        table_mayores.setColumnCount(6)
        table_mayores.setHorizontalHeaderLabels(['Cédula', 'Nombre', 'Fecha Ingreso', 'Estado Salud', 'Comportamiento', 'Delito'])
        
        table_mayores.setRowCount(len(registro_ppl['mayor']['Nombre']))
        
        for i in range(len(registro_ppl['mayor']['Nombre'])):
            table_mayores.setItem(i, 0, QTableWidgetItem(registro_ppl['mayor']['Cedula'][i]))
            table_mayores.setItem(i, 1, QTableWidgetItem(registro_ppl['mayor']['Nombre'][i]))
            table_mayores.setItem(i, 2, QTableWidgetItem(registro_ppl['mayor']['Fecha de Ingreso'][i]))
            table_mayores.setItem(i, 3, QTableWidgetItem(registro_ppl['mayor']['Estado de Salud'][i]))
            table_mayores.setItem(i, 4, QTableWidgetItem(registro_ppl['mayor']['Comportamiento'][i]))
            table_mayores.setItem(i, 5, QTableWidgetItem(registro_ppl['mayor']['Delito'][i]))
        
        mayores_layout.addWidget(table_mayores)
        mayores_widget.setLayout(mayores_layout)
        notebook.addTab(mayores_widget, "👨 PPL Mayores")
        
        # Pestaña 3: PPL Menores
        menores_widget = QWidget()
        menores_layout = QVBoxLayout()
        
        table_menores = QTableWidget()
        table_menores.setColumnCount(5)
        table_menores.setHorizontalHeaderLabels(['Tarjeta Identidad', 'Nombre', 'Fecha Ingreso', 'Estado Salud', 'Delito'])
        
        table_menores.setRowCount(len(registro_ppl['menor']['Nombre']))
        
        for i in range(len(registro_ppl['menor']['Nombre'])):
            table_menores.setItem(i, 0, QTableWidgetItem(registro_ppl['menor']['Tarjeta identidad'][i]))
            table_menores.setItem(i, 1, QTableWidgetItem(registro_ppl['menor']['Nombre'][i]))
            table_menores.setItem(i, 2, QTableWidgetItem(registro_ppl['menor']['Fecha de Ingreso'][i]))
            table_menores.setItem(i, 3, QTableWidgetItem(registro_ppl['menor']['Estado de Salud'][i]))
            table_menores.setItem(i, 4, QTableWidgetItem(registro_ppl['menor']['Delito'][i]))
        
        menores_layout.addWidget(table_menores)
        menores_widget.setLayout(menores_layout)
        notebook.addTab(menores_widget, "👶 PPL Menores")
        
        # Pestaña 4: PPL Traslado
        traslado_widget = QWidget()
        traslado_layout = QVBoxLayout()
        
        table_traslado = QTableWidget()
        table_traslado.setColumnCount(7)
        table_traslado.setHorizontalHeaderLabels(['Tipo', 'Identificación', 'Nombre', 'Fecha Ingreso', 'Estado Salud', 'Comportamiento', 'Delito'])
        
        # Calcular total de registros de traslado
        total_traslado = len(registro_ppl_traslado['mayor']['Nombre']) + len(registro_ppl_traslado['menor']['Nombre'])
        table_traslado.setRowCount(total_traslado)
        
        row = 0
        # Agregar datos de traslado mayores
        for i in range(len(registro_ppl_traslado['mayor']['Nombre'])):
            table_traslado.setItem(row, 0, QTableWidgetItem('Mayor'))
            table_traslado.setItem(row, 1, QTableWidgetItem(registro_ppl_traslado['mayor']['Cedula'][i]))
            table_traslado.setItem(row, 2, QTableWidgetItem(registro_ppl_traslado['mayor']['Nombre'][i]))
            table_traslado.setItem(row, 3, QTableWidgetItem(registro_ppl_traslado['mayor']['Fecha de Ingreso'][i]))
            table_traslado.setItem(row, 4, QTableWidgetItem(registro_ppl_traslado['mayor']['Estado de Salud'][i]))
            table_traslado.setItem(row, 5, QTableWidgetItem(registro_ppl_traslado['mayor']['Comportamiento'][i]))
            table_traslado.setItem(row, 6, QTableWidgetItem(registro_ppl_traslado['mayor']['Delito'][i]))
            row += 1
        
        # Agregar datos de traslado menores
        for i in range(len(registro_ppl_traslado['menor']['Nombre'])):
            table_traslado.setItem(row, 0, QTableWidgetItem('Menor'))
            table_traslado.setItem(row, 1, QTableWidgetItem(registro_ppl_traslado['menor']['Tarjeta identidad'][i]))
            table_traslado.setItem(row, 2, QTableWidgetItem(registro_ppl_traslado['menor']['Nombre'][i]))
            table_traslado.setItem(row, 3, QTableWidgetItem(registro_ppl_traslado['menor']['Fecha de Ingreso'][i]))
            table_traslado.setItem(row, 4, QTableWidgetItem(registro_ppl_traslado['menor']['Estado de Salud'][i]))
            table_traslado.setItem(row, 5, QTableWidgetItem(''))
            table_traslado.setItem(row, 6, QTableWidgetItem(registro_ppl_traslado['menor']['Delito'][i]))
            row += 1
        
        traslado_layout.addWidget(table_traslado)
        traslado_widget.setLayout(traslado_layout)
        notebook.addTab(traslado_widget, "🚚 PPL Traslado")
        
        layout.addWidget(notebook)
        
        # Botón para cerrar
        btn_cerrar = QPushButton("Cerrar")
        btn_cerrar.clicked.connect(dialog.accept)
        btn_cerrar.setStyleSheet("""
            QPushButton {
                background-color: #95a5a6;
                color: white;
                padding: 10px 20px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #7f8c8d;
            }
        """)
        layout.addWidget(btn_cerrar)
        
        dialog.setLayout(layout)
        dialog.exec_()
        
    def guardar_datos(self):
        """Guardar datos usando pandas con hoja de estadísticas"""
        try:
            archivo_excel = "GestorPPL.xlsx"
            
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
            
            # 5. Hoja Estadistica - NUEVA FUNCIONALIDAD
            delitos = registro_ppl['mayor']['Delito'] + registro_ppl['menor']['Delito']
            if delitos:
                conteo_delitos = Counter(delitos)
                datos_estadistica = []
                for delito, cantidad in conteo_delitos.items():
                    porcentaje = (cantidad / len(delitos)) * 100
                    datos_estadistica.append({
                        'Delito': delito,
                        'Cantidad': cantidad,
                        'Porcentaje': f"{porcentaje:.1f}%",
                        'Total_PPL': cantppl_registrados
                    })
                dataframes['Estadistica'] = pd.DataFrame(datos_estadistica)
            
            # Guardar archivo Excel
            with pd.ExcelWriter(archivo_excel, engine='openpyxl') as writer:
                for nombre_hoja, df in dataframes.items():
                    df.to_excel(writer, sheet_name=nombre_hoja, index=False)
            
            QMessageBox.information(self, "Éxito", "Datos guardados exitosamente en GestorPPL.xlsx")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Ocurrió un error al guardar los datos:\n{str(e)}")

"""
def agregar_datos_ejemplo():
    Agregar datos de ejemplo para probar la visualización
    global cantppl_registrados
    
    # Limpiar datos existentes
    for key in registro_encargados['suboficial']:
        registro_encargados['suboficial'][key].clear()
    for key in registro_encargados['oficial']:
        registro_encargados['oficial'][key].clear()
    for key in registro_ppl['mayor']:
        registro_ppl['mayor'][key].clear()
    for key in registro_ppl['menor']:
        registro_ppl['menor'][key].clear()
    for key in registro_ppl_traslado['mayor']:
        registro_ppl_traslado['mayor'][key].clear()
    for key in registro_ppl_traslado['menor']:
        registro_ppl_traslado['menor'][key].clear()
    
    # Datos de ejemplo para suboficiales
    registro_encargados['suboficial']['Rango'].append('Sargento Segundo')
    registro_encargados['suboficial']['Placa'].append('12345')
    registro_encargados['suboficial']['Nombre'].append('Juan Pérez')
    registro_encargados['suboficial']['Fecha entrada'].append('2024-01-15')
    registro_encargados['suboficial']['Turno'].append('Mañana')
    
    # Datos de ejemplo para oficiales
    registro_encargados['oficial']['Rango'].append('Teniente')
    registro_encargados['oficial']['Placa'].append('67890')
    registro_encargados['oficial']['Nombre'].append('María García')
    registro_encargados['oficial']['Fecha entrada'].append('2024-01-16')
    registro_encargados['oficial']['Turno'].append('Noche')
    
    # Datos de ejemplo para PPL mayores
    registro_ppl['mayor']['Cedula'].append('12345678')
    registro_ppl['mayor']['Nombre'].append('Carlos López')
    registro_ppl['mayor']['Fecha de Ingreso'].append('2024-01-17')
    registro_ppl['mayor']['Estado de Salud'].append('Bueno')
    registro_ppl['mayor']['Comportamiento'].append('Adecuado')
    registro_ppl['mayor']['Delito'].append('Robo')
    
    registro_ppl['mayor']['Cedula'].append('87654321')
    registro_ppl['mayor']['Nombre'].append('Ana Martínez')
    registro_ppl['mayor']['Fecha de Ingreso'].append('2024-01-18')
    registro_ppl['mayor']['Estado de Salud'].append('Regular')
    registro_ppl['mayor']['Comportamiento'].append('Problemático')
    registro_ppl['mayor']['Delito'].append('Tráfico de drogas')
    
    # Datos de ejemplo para PPL menores
    registro_ppl['menor']['Tarjeta identidad'].append('TI123456')
    registro_ppl['menor']['Nombre'].append('Pedro Sánchez')
    registro_ppl['menor']['Fecha de Ingreso'].append('2024-01-19')
    registro_ppl['menor']['Estado de Salud'].append('Bueno')
    registro_ppl['menor']['Delito'].append('Hurto')
    
    # Datos de ejemplo para PPL traslado
    registro_ppl_traslado['mayor']['Cedula'].append('11111111')
    registro_ppl_traslado['mayor']['Nombre'].append('Luis Rodríguez')
    registro_ppl_traslado['mayor']['Fecha de Ingreso'].append('2024-01-20')
    registro_ppl_traslado['mayor']['Estado de Salud'].append('Bueno')
    registro_ppl_traslado['mayor']['Comportamiento'].append('Adecuado')
    registro_ppl_traslado['mayor']['Delito'].append('Homicidio')
    
    registro_ppl_traslado['menor']['Tarjeta identidad'].append('TI789012')
    registro_ppl_traslado['menor']['Nombre'].append('Sofía Herrera')
    registro_ppl_traslado['menor']['Fecha de Ingreso'].append('2024-01-21')
    registro_ppl_traslado['menor']['Estado de Salud'].append('Regular')
    registro_ppl_traslado['menor']['Delito'].append('Violencia intrafamiliar')
    
    # Actualizar contador global
    cantppl_registrados = len(registro_ppl['mayor']['Nombre']) + len(registro_ppl['menor']['Nombre'])
    
    print("✅ Datos de ejemplo agregados correctamente:")
    print(f"   - Personal suboficiales: {len(registro_encargados['suboficial']['Nombre'])}")
    print(f"   - Personal oficiales: {len(registro_encargados['oficial']['Nombre'])}")
    print(f"   - PPL mayores: {len(registro_ppl['mayor']['Nombre'])}")
    print(f"   - PPL menores: {len(registro_ppl['menor']['Nombre'])}")
    print(f"   - PPL traslado mayores: {len(registro_ppl_traslado['mayor']['Nombre'])}")
    print(f"   - PPL traslado menores: {len(registro_ppl_traslado['menor']['Nombre'])}")
"""

def generar_y_guardar_datos_masivos(cantidad_ppl):
    """Genera una gran cantidad de datos de PPL y los guarda en Excel sin iniciar la GUI."""
    print(f"🚀 Iniciando la generación de {cantidad_ppl} registros de PPL...")
    
    global registro_ppl, registro_ppl_traslado, registro_encargados, cantppl_registrados, capacidad_ppls

    # --- Configuración ---
    capacidad_ppls = 500  # Capacidad del centro transitorio
    cantidad_encargados = 50  # 25 oficiales y 25 suboficiales

    # --- Limpiar datos existentes ---
    for reg_type in [registro_ppl, registro_ppl_traslado]:
        for age_group in ['mayor', 'menor']:
            for key in reg_type[age_group]:
                reg_type[age_group][key] = []
    
    for role in ['suboficial', 'oficial']:
        for key in registro_encargados[role]:
            registro_encargados[role][key] = []

    cantppl_registrados = 0

    # --- Datos de ejemplo para generación ---
    nombres = ["Carlos", "Andrés", "Juan", "Luis", "José", "Miguel", "David", "Javier", "Daniel", "Sergio", "María", "Ana", "Sofía", "Laura", "Valentina", "Camila", "Isabella", "Lucía", "Paula", "Elena"]
    apellidos = ["García", "Rodríguez", "González", "Hernández", "López", "Martínez", "Pérez", "Sánchez", "Ramírez", "Torres", "Ortiz", "Estrada", "Rojas", "Díaz", "Moreno"]
    rangos_suboficial = ['PT', 'SI', 'IT', 'IJ', 'SC', 'CM']
    rangos_oficial = ['ST', 'TE', 'CT', 'MY', 'TC', 'CR', 'BG', 'MG', 'GE']

    # --- Generar Encargados ---
    print(f"👮 Generando {cantidad_encargados} registros de personal...")
    for i in range(cantidad_encargados):
        fecha_entrada = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        turno = determinar_turno()
        nombre_completo = f"{random.choice(nombres)} {random.choice(apellidos)}"
        placa = str(random.randint(100000, 999999))

        if i % 2 == 0:  # Generar oficial
            registro_encargados['oficial']['Rango'].append(random.choice(rangos_oficial))
            registro_encargados['oficial']['Placa'].append(placa)
            registro_encargados['oficial']['Nombre'].append(nombre_completo)
            registro_encargados['oficial']['Fecha entrada'].append(fecha_entrada)
            registro_encargados['oficial']['Turno'].append(turno)
        else:  # Generar suboficial
            registro_encargados['suboficial']['Rango'].append(random.choice(rangos_suboficial))
            registro_encargados['suboficial']['Placa'].append(placa)
            registro_encargados['suboficial']['Nombre'].append(nombre_completo)
            registro_encargados['suboficial']['Fecha entrada'].append(fecha_entrada)
            registro_encargados['suboficial']['Turno'].append(turno)

    # --- Generar PPLs ---
    print(f"👥 Generando {cantidad_ppl} registros de PPL...")
    for i in range(cantidad_ppl):
        nombre = f"{random.choice(nombres)} {random.choice(apellidos)}"
        fecha_ingreso = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        estado_salud = random.choice(["Bueno", "Requiere Atención"])
        comportamiento = random.choice(["Bueno", "Malo"])
        tipo_delito = random.choice(delitos_colombia)
        
        es_mayor = random.random() < 0.8  # 80% mayor de edad, 20% menor

        if not es_mayor:  # Menor de edad
            identificacion = f"TI{random.randint(1000000, 9999999)}"
            (registro_ppl if cantppl_registrados < capacidad_ppls else registro_ppl_traslado)['menor']['Nombre'].append(nombre)
            (registro_ppl if cantppl_registrados < capacidad_ppls else registro_ppl_traslado)['menor']['Tarjeta identidad'].append(identificacion)
            (registro_ppl if cantppl_registrados < capacidad_ppls else registro_ppl_traslado)['menor']['Fecha de Ingreso'].append(fecha_ingreso)
            (registro_ppl if cantppl_registrados < capacidad_ppls else registro_ppl_traslado)['menor']['Estado de Salud'].append(estado_salud)
            (registro_ppl if cantppl_registrados < capacidad_ppls else registro_ppl_traslado)['menor']['Delito'].append(tipo_delito)
        else:  # Mayor de edad
            identificacion = str(random.randint(10000000, 99999999))
            (registro_ppl if cantppl_registrados < capacidad_ppls else registro_ppl_traslado)['mayor']['Nombre'].append(nombre)
            (registro_ppl if cantppl_registrados < capacidad_ppls else registro_ppl_traslado)['mayor']['Cedula'].append(identificacion)
            (registro_ppl if cantppl_registrados < capacidad_ppls else registro_ppl_traslado)['mayor']['Fecha de Ingreso'].append(fecha_ingreso)
            (registro_ppl if cantppl_registrados < capacidad_ppls else registro_ppl_traslado)['mayor']['Estado de Salud'].append(estado_salud)
            (registro_ppl if cantppl_registrados < capacidad_ppls else registro_ppl_traslado)['mayor']['Comportamiento'].append(comportamiento)
            (registro_ppl if cantppl_registrados < capacidad_ppls else registro_ppl_traslado)['mayor']['Delito'].append(tipo_delito)

        cantppl_registrados += 1
        if (i + 1) % 1000 == 0:
            print(f"   ... {i+1}/{cantidad_ppl} PPLs generados.")

    # --- Guardar datos ---
    print("💾 Guardando datos en GestorPPL.xlsx...")
    # Se necesita una instancia de VentanaPrincipal para llamar a guardar_datos,
    # pero no es necesario mostrar la GUI.
    app_dummy = QApplication.instance() or QApplication(sys.argv)
    ventana_dummy = VentanaPrincipal()
    ventana_dummy.guardar_datos()
    print("\n🎉 ¡Proceso completado! Se ha generado el archivo 'GestorPPL.xlsx' con 10,000 registros.")


def main():
    app = QApplication(sys.argv)
    
    # Configurar estilo de la aplicación
    app.setStyle('Fusion')
    
    # Agregar datos de ejemplo para probar
    #agregar_datos_ejemplo()
    
    # Crear ventana principal
    # Comprobar si se pasó un argumento para generar datos masivos
    if len(sys.argv) > 1 and sys.argv[1] == '--generar-datos':
        try:
            cantidad = int(sys.argv[2]) if len(sys.argv) > 2 else 10000
            generar_y_guardar_datos_masivos(cantidad)
        except ValueError:
            print("Error: La cantidad debe ser un número. Usando 10,000 por defecto.")
            generar_y_guardar_datos_masivos(10000)
    else:
        window = VentanaPrincipal()
        window.show()
        sys.exit(app.exec_())

if __name__ == '__main__':
    main()
