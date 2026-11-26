import sqlite3
import os
import urllib.request
import zipfile

# ─────────────────────────────────────────────
#  Configuración de rutas
# ─────────────────────────────────────────────
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH    = os.path.join(SCRIPT_DIR, 'moneyball.db')
ZIP_PATH   = os.path.join(SCRIPT_DIR, 'moneyball.zip')
ZIP_URL    = 'https://cdn.cs50.net/sql/2024/x/psets/1/moneyball.zip'

# ─────────────────────────────────────────────
#  Paso 0: Descargar la BD si no existe
# ─────────────────────────────────────────────
if not os.path.exists(DB_PATH):
    print("⚠️  No se encontró 'moneyball.db' en la carpeta del script.")
    print(f"📥 Descargando desde {ZIP_URL} ...")

    urllib.request.urlretrieve(ZIP_URL, ZIP_PATH)
    print("✅ Descarga completa. Descomprimiendo...")

    db_data = None
    with zipfile.ZipFile(ZIP_PATH, 'r') as z:
        for member in z.namelist():
            if member.endswith('moneyball.db'):
                db_data = z.read(member)
                break

    if db_data:
        with open(DB_PATH, 'wb') as f:
            f.write(db_data)
        print("✅ Base de datos extraída correctamente.")
    else:
        print("❌ No se encontró moneyball.db dentro del ZIP.")
        exit(1)

    os.remove(ZIP_PATH)
    print(f"✅ Base de datos lista en: {DB_PATH}\n")
else:
    print(f"✅ Base de datos encontrada en: {DB_PATH}\n")

# ─────────────────────────────────────────────
#  Paso 1: Conectar a la base de datos
# ─────────────────────────────────────────────
conn   = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# ─────────────────────────────────────────────
#  Info: Mostrar tablas disponibles
# ─────────────────────────────────────────────
print("=" * 70)
print("  📋 TABLAS DISPONIBLES EN LA BASE DE DATOS:")
print("=" * 70)
cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
tablas = cursor.fetchall()
for t in tablas:
    print(f"    • {t[0]}")

# ─────────────────────────────────────────────
#  Info: Mostrar equipos disponibles
# ─────────────────────────────────────────────
print()
print("=" * 70)
print("  ⚾ EQUIPOS DISPONIBLES PARA CONSULTAR:")
print("=" * 70)
cursor.execute("SELECT DISTINCT name FROM teams ORDER BY name;")
equipos = cursor.fetchall()
for i, (nombre,) in enumerate(equipos, 1):
    print(f"  {i:>3}. {nombre}")
print("=" * 70)

# ─────────────────────────────────────────────
#  Paso 2: Pedir parámetro al usuario
# ─────────────────────────────────────────────
print()
nombre_equipo = input("🔍 Ingrese el nombre del equipo (o parte de él): ").strip()

# ─────────────────────────────────────────────
#  Paso 3: Consulta sobre cuatro tablas:
#          players, performances, teams, salaries
# ─────────────────────────────────────────────
query = """
    SELECT
        p.first_name || ' ' || p.last_name  AS jugador,
        t.name                               AS equipo,
        perf.year                            AS año,
        perf.HR                              AS home_runs,
        s.salary                             AS salario
    FROM players p
    JOIN performances perf ON p.id          = perf.player_id
    JOIN teams t            ON perf.team_id  = t.id
    JOIN salaries s         ON s.player_id   = p.id
                           AND s.year        = perf.year
                           AND s.team_id     = perf.team_id
    WHERE t.name LIKE ?
    ORDER BY perf.year DESC, perf.HR DESC
    LIMIT 15;
"""

# ─────────────────────────────────────────────
#  Paso 4: Ejecutar consulta con parámetro
# ─────────────────────────────────────────────
cursor.execute(query, (f"%{nombre_equipo}%",))

# ─────────────────────────────────────────────
#  Paso 5: Obtener y mostrar resultados
# ─────────────────────────────────────────────
resultados = cursor.fetchall()

if not resultados:
    print(f"\n⚠️  No se encontraron resultados para: '{nombre_equipo}'")
    print("    Verifique que el nombre coincida con alguno de los equipos listados arriba.")
else:
    print(f"\n{'─'*70}")
    print(f"  Resultados para: {nombre_equipo}")
    print(f"{'─'*70}")
    print(f"  {'Jugador':<24} {'Año':<6} {'HR':>4}  {'Salario':>13}")
    print(f"{'─'*70}")
    for jugador, equipo, año, hr, salario in resultados:
        print(f"  {jugador:<24} {año:<6} {hr:>4}  ${salario:>12,.0f}")
    print(f"{'─'*70}")
    print(f"  Total de registros mostrados: {len(resultados)}")

# ─────────────────────────────────────────────
#  Paso 6: Cerrar conexión
# ─────────────────────────────────────────────
conn.close()
print("\n✅ Conexión cerrada correctamente.")