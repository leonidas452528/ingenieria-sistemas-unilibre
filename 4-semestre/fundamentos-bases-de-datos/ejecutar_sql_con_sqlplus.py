'''
Este script ejecuta un archivo .sql utilizando sqlplus.
'''
import subprocess
import os

# --- Configuración de la Conexión a Oracle ---
DB_USER = "system" #aqui cambian el usuario por el que hayan creado 
DB_PASSWORD = "manager" #con la contraseña que hayan puesto

# --- Ruta al archivo SQL ---
# Obtiene la ruta del directorio donde se está ejecutando el script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SQL_FILE_PATH = os.path.join(BASE_DIR, "ejercicio.sql")

def ejecutar_script_sql_con_sqlplus():
    '''
    Ejecuta el script SQL utilizando sqlplus.
    '''
    try:
        print(f"Intentando ejecutar el script {SQL_FILE_PATH} con sqlplus...")

        # Construir el comando de sqlplus
        comando = [
            "sqlplus",
            f"{DB_USER}/{DB_PASSWORD}",
            f"@{SQL_FILE_PATH}"
        ]

        # Ejecutar el comando
        resultado = subprocess.run(comando, capture_output=True, text=True, check=True)

        # Imprimir la salida estándar
        print("Salida de sqlplus:")
        print(resultado.stdout)

        print("Script SQL ejecutado correctamente.")

    except FileNotFoundError:
        print("Error: El comando 'sqlplus' no se encontró.")
        print("Asegúrate de que Oracle Client o la base de datos Oracle estén instalados y de que 'sqlplus' esté en el PATH del sistema.")
    except subprocess.CalledProcessError as e:
        print("Error al ejecutar sqlplus:")
        print(e.stdout)
        print(e.stderr)
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    ejecutar_script_sql_con_sqlplus()
