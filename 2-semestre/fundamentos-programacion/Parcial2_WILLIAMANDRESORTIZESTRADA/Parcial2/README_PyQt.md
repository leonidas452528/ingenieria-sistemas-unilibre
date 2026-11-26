# Sistema de Gestión de PPL - Versión PyQt5

## 🚀 Instalación y Configuración

### Requisitos Previos
- Python 3.7 o superior
- pip (gestor de paquetes de Python)

### Instalación de Dependencias

1. **Instalar PyQt5 y dependencias:**
```bash
pip install -r requirements.txt
```

O instalar manualmente:
```bash
pip install PyQt5==5.15.9
pip install pandas==2.0.3
pip install openpyxl==3.1.2
```

### Ejecutar la Aplicación

```bash
python Parcial2PyQt.py
```

## 🎨 Características de la Versión PyQt

### ✨ Mejoras Visuales
- **Interfaz moderna**: Diseño profesional con PyQt5
- **Estilos personalizados**: CSS-like styling para componentes
- **Colores profesionales**: Esquema de colores azul, gris y verde
- **Tipografía mejorada**: Fuentes Arial con diferentes pesos
- **Efectos hover**: Interactividad visual mejorada

### 🏗️ Arquitectura Mejorada
- **Clases organizadas**: Cada ventana es una clase separada
- **Herencia de QDialog**: Ventanas modales profesionales
- **Manejo de eventos**: Sistema de señales y slots de PyQt
- **Layouts avanzados**: QVBoxLayout, QHBoxLayout, QFormLayout
- **Componentes nativos**: QTableWidget, QTabWidget, QComboBox

### 🔧 Funcionalidades Implementadas

#### 1. **Ventana Principal (VentanaPrincipal)**
- Diseño con QGroupBox para secciones organizadas
- Botones con estilos personalizados
- Información del sistema en tiempo real
- Layout responsivo y profesional

#### 2. **Registro de Suboficial (VentanaSuboficial)**
- Formulario con QFormLayout
- Combobox para rangos (PT, SI, IT, IJ, SC, CM)
- Validación de campos obligatorios
- Integración con ventana principal

#### 3. **Registro de Oficial (VentanaOficial)**
- Formulario completo con todos los campos
- Combobox para rangos (ST, TE, CT, MY, TC, CR, BG, MG, GE)
- Botón de guardar datos integrado
- Validación de datos numéricos

#### 4. **Registro de PPL (VentanaRegistroPPL)**
- Formulario extenso con todos los campos
- Comboboxes de solo lectura para opciones predefinidas
- Validación completa de datos
- Manejo de mayores y menores de edad

#### 5. **Reportes y Estadísticas**
- **VentanaReporte**: Texto de solo lectura con scrollbar
- **VentanaEstadisticas**: Estadísticas ordenadas por frecuencia
- Fuente Consolas para mejor legibilidad
- Información temporal automática

#### 6. **Gestión de Datos Excel**
- **Importación**: Diálogo nativo para seleccionar archivos
- **Visualización**: Tablas organizadas en pestañas
- **Exportación**: Guardado con pandas y openpyxl
- **Manejo de errores**: Mensajes informativos

### 🎯 Ventajas de PyQt5 vs Tkinter

#### **Rendimiento**
- ✅ Mejor rendimiento con aplicaciones grandes
- ✅ Menos consumo de memoria
- ✅ Interfaz más fluida

#### **Apariencia**
- ✅ Aspecto nativo del sistema operativo
- ✅ Estilos CSS-like más potentes
- ✅ Componentes más modernos

#### **Funcionalidad**
- ✅ Más widgets disponibles
- ✅ Mejor manejo de eventos
- ✅ Sistema de señales y slots

#### **Profesionalismo**
- ✅ Interfaz más pulida
- ✅ Mejor experiencia de usuario
- ✅ Estándares de la industria

### 📋 Estructura del Código

```
Parcial2PyQt.py
├── ModernStyle (clase para estilos)
├── VentanaSuboficial (QDialog)
├── VentanaOficial (QDialog)
├── VentanaRegistroPPL (QDialog)
├── VentanaReporte (QDialog)
├── VentanaEstadisticas (QDialog)
├── VentanaPrincipal (QMainWindow)
└── main() (función principal)
```

### 🎨 Sistema de Estilos

La clase `ModernStyle` proporciona estilos CSS-like para:
- Botones con efectos hover
- Campos de entrada con focus
- Tablas con selección
- Pestañas con estados
- Colores consistentes

### 🔄 Migración desde Tkinter

**Cambios principales:**
- `tk.Tk()` → `QMainWindow`
- `tk.Toplevel()` → `QDialog`
- `tk.Button()` → `QPushButton`
- `tk.Entry()` → `QLineEdit`
- `tk.Label()` → `QLabel`
- `ttk.Combobox()` → `QComboBox`
- `tk.Text()` → `QTextEdit`

**Beneficios de la migración:**
- Código más limpio y organizado
- Mejor separación de responsabilidades
- Interfaz más profesional
- Mayor flexibilidad en el diseño

### 🚀 Próximas Mejoras Sugeridas

1. **Base de datos**: Integrar SQLite para persistencia
2. **Reportes PDF**: Generar reportes en formato PDF
3. **Gráficos**: Agregar gráficos estadísticos
4. **Temas**: Sistema de temas claro/oscuro
5. **Internacionalización**: Soporte multiidioma
6. **Logging**: Sistema de logs para auditoría

### 📞 Soporte

Para problemas o mejoras, contactar al desarrollador del sistema.

---

**Versión**: PyQt5  
**Desarrollado para**: Policía Nacional de Colombia  
**Propósito**: Gestión eficiente de Personas Privadas de la Libertad
