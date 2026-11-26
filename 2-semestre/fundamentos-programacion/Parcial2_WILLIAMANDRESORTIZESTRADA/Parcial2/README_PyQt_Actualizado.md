# Sistema de Gestión de PPL - PyQt

## Descripción
Sistema completo de gestión de Personas Privadas de la Libertad (PPL) desarrollado con PyQt5, que incluye funcionalidades avanzadas de estadísticas y gráficas de pastel.

## Características Principales

### 🏢 Gestión de Personal
- **Registro de Suboficiales**: PT, SI, IT, IJ, SC, CM
- **Registro de Oficiales**: ST, TE, CT, MY, TC, CR, BG, MG, GE
- **Gestión automática de turnos** basada en la hora actual
- **Control de capacidad máxima** de PPL por estación

### 👥 Gestión de PPL
- **Registro de PPL Mayores**: Con cédula, comportamiento y estado de salud
- **Registro de PPL Menores**: Con tarjeta de identidad (Ley 1098 de 2006)
- **Sistema de traslado automático** cuando se excede la capacidad
- **Control de delitos** con lista completa de delitos colombianos

### 📊 Estadísticas Avanzadas
- **Gráficas de pastel interactivas** de delitos más cometidos
- **Estadísticas detalladas** con porcentajes y frecuencias
- **Exportación a Excel** con hoja "Estadística" dedicada
- **Visualización en tiempo real** de datos

### 📁 Gestión de Datos
- **Importación desde Excel** de datos existentes
- **Exportación completa** a archivos Excel con múltiples hojas
- **Visualización de datos** en tablas organizadas
- **Respaldo automático** de información

## Nuevas Funcionalidades Implementadas

### 🥧 Gráficas de Pastel
- Visualización interactiva de delitos más cometidos
- Colores diferenciados para cada tipo de delito
- Porcentajes automáticos calculados
- Exportación de gráficas a archivos Excel

### 📈 Hoja "Estadística" en Excel
- **Delito**: Nombre del delito cometido
- **Cantidad**: Número de veces cometido
- **Porcentaje**: Porcentaje respecto al total
- **Total_PPL**: Total de PPL registrados

### 🎨 Interfaz Moderna
- Diseño responsivo con PyQt5
- Estilos CSS integrados
- Ventanas modales organizadas
- Pestañas para mejor organización de datos

## Instalación

### Requisitos del Sistema
- Python 3.7+
- PyQt5
- pandas
- openpyxl
- matplotlib

### Instalación de Dependencias
```bash
pip install -r requirements.txt
```

### Ejecución
```bash
python Parcial2Final.py
```

## Estructura del Proyecto

```
Parcial2/
├── Parcial2Final.py          # Aplicación principal PyQt
├── Parcial2PyQt.py           # Versión anterior PyQt
├── Parcial2Tkinter.py        # Versión Tkinter original
├── requirements.txt          # Dependencias del proyecto
├── README_PyQt_Actualizado.md # Este archivo
└── GestorPPL.xlsx           # Archivo Excel generado
```

## Funcionalidades de Excel

### Hojas Generadas
1. **Minuta**: Personal encargado (oficiales y suboficiales)
2. **Registro_PPL_mayores**: PPL mayores de edad
3. **Registro_PPL_menores**: PPL menores de edad
4. **PPL_traslado**: PPL que exceden capacidad
5. **Estadistica**: **NUEVA** - Estadísticas de delitos con gráficas

### Campos de la Hoja Estadística
- **Delito**: Tipo de delito cometido
- **Cantidad**: Frecuencia del delito
- **Porcentaje**: Porcentaje del total
- **Total_PPL**: Total de PPL registrados

## Uso del Sistema

### 1. Registro Inicial
1. Registrar Suboficial (obligatorio)
2. Registrar Oficial con capacidad máxima
3. El sistema actualiza automáticamente la información

### 2. Gestión de PPL
1. Registrar PPL (mayores o menores)
2. El sistema maneja automáticamente el traslado si excede capacidad
3. Generar reportes detallados

### 3. Estadísticas
1. Acceder a "Estadísticas de Delitos"
2. Ver estadísticas en texto
3. Visualizar gráfica de pastel interactiva
4. Exportar a Excel con hoja "Estadística"

### 4. Gestión de Datos
1. Importar datos desde Excel existente
2. Visualizar datos en tablas organizadas
3. Guardar todos los datos con estadísticas

## Características Técnicas

### Tecnologías Utilizadas
- **PyQt5**: Interfaz gráfica moderna
- **pandas**: Manipulación de datos
- **openpyxl**: Generación de archivos Excel
- **matplotlib**: Generación de gráficas
- **Counter**: Análisis estadístico

### Arquitectura
- **Patrón MVC**: Separación de lógica y presentación
- **Ventanas modales**: Organización clara de funcionalidades
- **Gestión de estado**: Variables globales para datos
- **Validación de entrada**: Verificación de datos antes de procesar

## Mejoras Implementadas

### ✅ Migración Completa Tkinter → PyQt
- Interfaz moderna y responsiva
- Mejor organización de código
- Ventanas modales profesionales

### ✅ Funcionalidad de Estadísticas
- Gráficas de pastel interactivas
- Hoja "Estadística" en Excel
- Análisis automático de delitos más frecuentes

### ✅ Gestión Avanzada de Datos
- Importación desde Excel
- Visualización en tablas
- Exportación completa con estadísticas

### ✅ Experiencia de Usuario
- Diseño intuitivo
- Validación de datos
- Mensajes informativos
- Control de errores

## Autor
**William Andres Ortiz Estrada**  
Universidad Libre - Cali  
Fundamentos de Programación - Parcial 2

## Licencia
Proyecto académico para fines educativos.

---

*Sistema desarrollado para la gestión eficiente de Personas Privadas de la Libertad en estaciones de policía colombianas.*
