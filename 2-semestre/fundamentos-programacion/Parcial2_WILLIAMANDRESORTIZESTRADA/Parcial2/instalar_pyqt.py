#!/usr/bin/env python3
"""
Script de instalación para el Sistema de Gestión de PPL con PyQt5
"""

import subprocess
import sys
import os

def instalar_dependencias():
    """Instalar las dependencias necesarias para PyQt5"""
    print("🚀 Instalando dependencias para PyQt5...")
    
    dependencias = [
        "PyQt5==5.15.9",
        "pandas==2.0.3", 
        "openpyxl==3.1.2"
    ]
    
    for dep in dependencias:
        try:
            print(f"📦 Instalando {dep}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", dep])
            print(f"✅ {dep} instalado correctamente")
        except subprocess.CalledProcessError as e:
            print(f"❌ Error instalando {dep}: {e}")
            return False
    
    return True

def verificar_instalacion():
    """Verificar que PyQt5 esté instalado correctamente"""
    try:
        import PyQt5
        print("✅ PyQt5 está instalado correctamente")
        return True
    except ImportError:
        print("❌ PyQt5 no está instalado")
        return False

def ejecutar_aplicacion():
    """Ejecutar la aplicación PyQt"""
    try:
        print("🎯 Ejecutando aplicación PyQt...")
        subprocess.run([sys.executable, "Parcial2PyQt.py"])
    except FileNotFoundError:
        print("❌ No se encontró el archivo Parcial2PyQt.py")
    except Exception as e:
        print(f"❌ Error ejecutando la aplicación: {e}")

def main():
    """Función principal"""
    print("=" * 60)
    print("🏛️  SISTEMA DE GESTIÓN DE PPL - INSTALADOR PyQt5")
    print("=" * 60)
    
    # Verificar Python
    if sys.version_info < (3, 7):
        print("❌ Se requiere Python 3.7 o superior")
        return
    
    print(f"✅ Python {sys.version} detectado")
    
    # Instalar dependencias
    if not instalar_dependencias():
        print("❌ Error en la instalación de dependencias")
        return
    
    # Verificar instalación
    if not verificar_instalacion():
        print("❌ Error en la verificación de PyQt5")
        return
    
    print("\n🎉 ¡Instalación completada exitosamente!")
    print("\n📋 Archivos disponibles:")
    print("   • Parcial2PyQt.py - Aplicación principal")
    print("   • requirements.txt - Dependencias")
    print("   • README_PyQt.md - Documentación")
    
    # Preguntar si ejecutar la aplicación
    respuesta = input("\n🚀 ¿Desea ejecutar la aplicación ahora? (s/n): ").lower()
    if respuesta in ['s', 'si', 'sí', 'y', 'yes']:
        ejecutar_aplicacion()
    else:
        print("\n📝 Para ejecutar la aplicación manualmente:")
        print("   python Parcial2PyQt.py")

if __name__ == "__main__":
    main()
