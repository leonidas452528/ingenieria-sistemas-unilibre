'''
Este script se conecta a una base de datos Oracle y ejecuta un archivo .sql.
'''
import oracledb
import os

# --- Configuración de la Conexión a Oracle ---
# Reemplaza estos valores con tus credenciales de Oracle.
# Es posible que necesites pedirle estos datos a tu administrador de base de datos (DBA).
DB_USER = "fbd"
DB_PASSWORD = "12345"

# El DSN (Data Source Name) es la dirección de tu base de datos.
# Puede ser una cadena como "localhost:1521/XEPDB1" o una configuración de TNSNAMES.
# Ejemplo para una base de datos local Express Edition (XE):
# DB_DSN = "localhost:1521/XEPDB1"
DB_DSN = "localhost:1521/XEPDB1"

# --- Ruta al archivo SQL ---
# Obtiene la ruta del directorio donde se está ejecutando el script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SQL_FILE_PATH = os.path.join(os.path.dirname(__file__), "ejercicio - copia.sql")

def ejecutar_script_sql():
    '''
    Se conecta a la base de datos y ejecuta el script SQL del archivo.
    '''
    try:
        print(f"Intentando conectar a la base de datos Oracle...")
        # Establecer la conexión con la base de datos
        with oracledb.connect(user=DB_USER, password=DB_PASSWORD, dsn=DB_DSN) as connection:
            print("¡Conexión exitosa!")
            with connection.cursor() as cursor:
                print(f"Leyendo el archivo SQL: {SQL_FILE_PATH}")
                with open(SQL_FILE_PATH, 'r', encoding='utf-8') as sql_file:
                    # Lee el contenido del archivo y lo separa en comandos individuales
                    # El script original usa '/' en una nueva línea como separador, pero
                    # aquí lo manejaremos por sentencias separadas por ';'
                    sql_script = sql_file.read()
                    # Elimina el separador ALTER SESSION para evitar problemas
                    sql_script = sql_script.split(";")
                    # Filtra sentencias vacías
                    statements = [s.strip() for s in sql_script if s.strip()]

                    print("Ejecutando script SQL...")
                    for statement in statements:
                        try:
                            # Omitir la configuración de sesión que puede no ser permitida
                            if "ALTER SESSION" not in statement.upper():
                                cursor.execute(statement)
                        except oracledb.DatabaseError as e:
                            print(f"Error al ejecutar la sentencia: {statement}")
                            print(f"Error de Oracle: {e}")
                            # Decide si quieres detener el script en caso de error
                            # connection.rollback() 
                            # return

                    # Confirma los cambios en la base de datos
                    connection.commit()
                    print("Script SQL ejecutado y cambios confirmados correctamente.")

    except oracledb.DatabaseError as e:
        print(f"Error al conectar o interactuar con la base de datos Oracle: {e}")
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo SQL en la ruta: {SQL_FILE_PATH}")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    ejecutar_script_sql()
