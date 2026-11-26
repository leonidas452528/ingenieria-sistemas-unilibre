"""
routers/estudiantes.py
Endpoints REST para el CRUD de estudiantes.
"""

from typing import Optional
from fastapi import APIRouter, Query, UploadFile, File, Form, HTTPException, status
from fastapi.responses import JSONResponse

from services.estudiante_service import EstudianteService
from schemas.estudiante_schema import (
    EstudianteCrear,
    EstudianteActualizar,
    EstudianteRespuesta,
    PaginaEstudiantes,
)
from utils.upload import guardar_foto

router = APIRouter(prefix="/api/estudiantes", tags=["Estudiantes"])
_svc = EstudianteService()


# ── GET /api/estudiantes ─────────────────────────────────────────────
@router.get("", response_model=PaginaEstudiantes)
def listar(
    pagina: int = Query(1, ge=1),
    por_pagina: int = Query(10, ge=1, le=100),
    busqueda: Optional[str] = Query(None),
    orden: str = Query("id"),
    direccion: str = Query("ASC"),
):
    """Lista paginada con filtro y ordenamiento."""
    return _svc.listar_paginado(pagina, por_pagina, busqueda, orden, direccion)


# ── GET /api/estudiantes/{id} ────────────────────────────────────────
@router.get("/{estudiante_id}", response_model=EstudianteRespuesta)
def detalle(estudiante_id: str):
    """Retorna un estudiante por su ID."""
    return _svc.obtener(estudiante_id)


# ── POST /api/estudiantes ────────────────────────────────────────────
@router.post("", response_model=EstudianteRespuesta, status_code=status.HTTP_201_CREATED)
def crear(datos: EstudianteCrear):
    """Crea un nuevo estudiante (JSON)."""
    return _svc.crear(datos)


# ── POST /api/estudiantes/{id}/foto ──────────────────────────────────
@router.post("/{estudiante_id}/foto", response_model=EstudianteRespuesta)
def subir_foto(
    estudiante_id: str,
    foto: UploadFile = File(...),
):
    """Sube o reemplaza la foto de un estudiante."""
    ruta = guardar_foto(foto)
    return _svc.actualizar_foto(estudiante_id, ruta)


# ── PUT /api/estudiantes/{id} ────────────────────────────────────────
@router.put("/{estudiante_id}", response_model=EstudianteRespuesta)
def actualizar(estudiante_id: str, datos: EstudianteActualizar):
    """Actualiza campos de un estudiante."""
    return _svc.actualizar(estudiante_id, datos)


# ── DELETE /api/estudiantes/{id}/foto ────────────────────────────────
@router.delete("/{estudiante_id}/foto", response_model=EstudianteRespuesta)
def eliminar_foto(estudiante_id: str):
    """Elimina la foto de perfil de un estudiante."""
    return _svc.eliminar_foto(estudiante_id)


# ── DELETE /api/estudiantes/{id} ─────────────────────────────────────
@router.delete("/{estudiante_id}")
def eliminar(estudiante_id: str):
    """Elimina un estudiante."""
    return _svc.eliminar(estudiante_id)
