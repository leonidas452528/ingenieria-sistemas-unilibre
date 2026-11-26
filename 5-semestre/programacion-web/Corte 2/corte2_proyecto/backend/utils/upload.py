"""
utils/upload.py
Manejo seguro de archivos subidos (fotos de estudiantes).
"""

import os
import uuid
from fastapi import UploadFile, HTTPException, status

UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "..", "static", "uploads")
EXTENSIONES_PERMITIDAS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
TAMANIO_MAXIMO_MB = 5


def _asegurar_directorio() -> None:
    os.makedirs(UPLOAD_DIR, exist_ok=True)


def guardar_foto(archivo: UploadFile) -> str:
    """
    Guarda la foto en disco y retorna la ruta relativa para almacenar en BD.
    Lanza HTTPException si el archivo no es válido.
    """
    _asegurar_directorio()

    # Validar extensión
    _, ext = os.path.splitext(archivo.filename or "")
    ext = ext.lower()
    if ext not in EXTENSIONES_PERMITIDAS:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Extensión no permitida. Use: {', '.join(EXTENSIONES_PERMITIDAS)}",
        )

    # Leer contenido y validar tamaño
    contenido = archivo.file.read()
    if len(contenido) > TAMANIO_MAXIMO_MB * 1024 * 1024:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"La foto no puede superar {TAMANIO_MAXIMO_MB} MB",
        )

    # Nombre único para evitar colisiones
    nombre_archivo = f"{uuid.uuid4().hex}{ext}"
    ruta_completa = os.path.join(UPLOAD_DIR, nombre_archivo)

    with open(ruta_completa, "wb") as f:
        f.write(contenido)

    return f"uploads/{nombre_archivo}"


def eliminar_foto(ruta_relativa: str) -> None:
    """Elimina una foto del disco si existe (no lanza error si no existe)."""
    if not ruta_relativa:
        return
    ruta = os.path.join(os.path.dirname(__file__), "..", "static", ruta_relativa)
    if os.path.isfile(ruta):
        os.remove(ruta)
