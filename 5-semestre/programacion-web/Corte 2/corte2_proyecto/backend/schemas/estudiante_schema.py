"""
schemas/estudiante_schema.py
Modelos Pydantic para validación y serialización.
IDs son strings (ObjectId de MongoDB serializado a hex).
"""

from __future__ import annotations
from typing import Optional
from pydantic import BaseModel, EmailStr, field_validator
import bleach

ALLOWED_TAGS = [
    "p", "br", "strong", "em", "u", "s",
    "ul", "ol", "li", "a", "h1", "h2", "h3",
    "blockquote", "span",
]
ALLOWED_ATTRS = {"a": ["href", "title", "target"], "span": ["style"]}


class EstudianteCrear(BaseModel):
    nombre: str
    email: EmailStr
    descripcion: Optional[str] = None
    pais_id: Optional[str] = None
    ciudad_id: Optional[str] = None

    @field_validator("nombre")
    @classmethod
    def nombre_no_vacio(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("El nombre no puede estar vacío")
        return v

    @field_validator("descripcion")
    @classmethod
    def sanitizar_html(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return v
        return bleach.clean(v, tags=ALLOWED_TAGS, attributes=ALLOWED_ATTRS)


class EstudianteActualizar(BaseModel):
    nombre: Optional[str] = None
    email: Optional[EmailStr] = None
    descripcion: Optional[str] = None
    pais_id: Optional[str] = None
    ciudad_id: Optional[str] = None

    @field_validator("nombre")
    @classmethod
    def nombre_no_vacio(cls, v: Optional[str]) -> Optional[str]:
        if v is not None:
            v = v.strip()
            if not v:
                raise ValueError("El nombre no puede estar vacío")
        return v

    @field_validator("descripcion")
    @classmethod
    def sanitizar_html(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return v
        return bleach.clean(v, tags=ALLOWED_TAGS, attributes=ALLOWED_ATTRS)


class EstudianteRespuesta(BaseModel):
    id: str
    nombre: str
    email: str
    descripcion: Optional[str] = None
    foto: Optional[str] = None
    pais_id: Optional[str] = None
    ciudad_id: Optional[str] = None
    pais_nombre: Optional[str] = None
    ciudad_nombre: Optional[str] = None

    model_config = {"from_attributes": True}


class PaginaEstudiantes(BaseModel):
    total: int
    pagina: int
    por_pagina: int
    total_paginas: int
    datos: list[EstudianteRespuesta]
