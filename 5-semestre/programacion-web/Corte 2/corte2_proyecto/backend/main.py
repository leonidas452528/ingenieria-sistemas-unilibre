"""
main.py
Punto de entrada de la aplicación FastAPI.
Configura CORS, monta archivos estáticos y registra routers.
"""

import sys
import os

# Asegurar que Python encuentre los módulos del proyecto
sys.path.insert(0, os.path.dirname(__file__))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from routers import estudiantes_router, geo_router

# ── Instancia principal ──────────────────────────────────────────────
app = FastAPI(
    title="CRUD Estudiantes — Universidad Libre Cali",
    description="API REST con FastAPI + MongoDB. Corte 2.",
    version="1.0.0",
)

# ── CORS (permite que el frontend consuma la API) ────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # En producción especificar dominio exacto
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Archivos estáticos (fotos subidas) ───────────────────────────────
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
os.makedirs(os.path.join(STATIC_DIR, "uploads"), exist_ok=True)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

# ── Registrar routers ────────────────────────────────────────────────
app.include_router(estudiantes_router)
app.include_router(geo_router)


# ── Health check ────────────────────────────────────────────────────
@app.get("/health", tags=["Salud"])
def raiz():
    return {"estado": "ok", "mensaje": "API CRUD Estudiantes activa"}

# ── Frontend (debe montarse AL FINAL, después de todos los routers) ──
FRONTEND_DIR = os.path.join(os.path.dirname(__file__), "..", "frontend")
app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
