"""
seed.py
Pobla la base de datos MongoDB con datos de prueba.
Ejecutar una sola vez: python seed.py
"""

import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from database.connection import get_db

db = get_db()

# Limpiar colecciones existentes
db["paises"].drop()
db["ciudades"].drop()
db["estudiantes"].drop()

# ── Países ────────────────────────────────────────────────────────────
paises_data = ["Colombia", "México", "Argentina", "España", "Estados Unidos"]
resultado = db["paises"].insert_many([{"nombre": n} for n in paises_data])
paises_ids = resultado.inserted_ids

# Mapa nombre → ObjectId
paises = {n: oid for n, oid in zip(paises_data, paises_ids)}

# ── Ciudades ──────────────────────────────────────────────────────────
ciudades_data = [
    ("Bogotá",        "Colombia"),
    ("Cali",          "Colombia"),
    ("Medellín",      "Colombia"),
    ("Ciudad México", "México"),
    ("Guadalajara",   "México"),
    ("Monterrey",     "México"),
    ("Buenos Aires",  "Argentina"),
    ("Córdoba",       "Argentina"),
    ("Rosario",       "Argentina"),
    ("Madrid",        "España"),
    ("Barcelona",     "España"),
    ("Valencia",      "España"),
    ("Nueva York",    "Estados Unidos"),
    ("Los Ángeles",   "Estados Unidos"),
    ("Chicago",       "Estados Unidos"),
]

resultado = db["ciudades"].insert_many([
    {"nombre": nombre, "pais_id": paises[pais]}
    for nombre, pais in ciudades_data
])
ciudades_ids = {nombre: oid for (nombre, _), oid in zip(ciudades_data, resultado.inserted_ids)}

# ── Estudiantes de prueba ─────────────────────────────────────────────
from datetime import datetime, timezone

db["estudiantes"].insert_many([
    {
        "nombre":      "Ana García",
        "email":       "ana@uni.edu",
        "descripcion": "<p>Estudiante de <strong>Ingeniería</strong>.</p>",
        "foto":        None,
        "pais_id":     paises["Colombia"],
        "ciudad_id":   ciudades_ids["Cali"],
        "creado_en":   datetime.now(timezone.utc),
    },
    {
        "nombre":      "Luis Pérez",
        "email":       "luis@uni.edu",
        "descripcion": "<p>Apasionado por el <em>desarrollo web</em>.</p>",
        "foto":        None,
        "pais_id":     paises["Colombia"],
        "ciudad_id":   ciudades_ids["Bogotá"],
        "creado_en":   datetime.now(timezone.utc),
    },
    {
        "nombre":      "María López",
        "email":       "maria@uni.edu",
        "descripcion": "<p>Investigadora en <strong>IA</strong>.</p>",
        "foto":        None,
        "pais_id":     paises["México"],
        "ciudad_id":   ciudades_ids["Ciudad México"],
        "creado_en":   datetime.now(timezone.utc),
    },
    {
        "nombre":      "Carlos Ruiz",
        "email":       "carlos@uni.edu",
        "descripcion": "<p>Desarrollador <em>full stack</em>.</p>",
        "foto":        None,
        "pais_id":     paises["España"],
        "ciudad_id":   ciudades_ids["Madrid"],
        "creado_en":   datetime.now(timezone.utc),
    },
    {
        "nombre":      "Sofía Torres",
        "email":       "sofia@uni.edu",
        "descripcion": "<p>Diseñadora UX/UI.</p>",
        "foto":        None,
        "pais_id":     paises["Argentina"],
        "ciudad_id":   ciudades_ids["Buenos Aires"],
        "creado_en":   datetime.now(timezone.utc),
    },
])

print("Base de datos poblada correctamente.")
print(f"  Países:      {db['paises'].count_documents({})}")
print(f"  Ciudades:    {db['ciudades'].count_documents({})}")
print(f"  Estudiantes: {db['estudiantes'].count_documents({})}")
