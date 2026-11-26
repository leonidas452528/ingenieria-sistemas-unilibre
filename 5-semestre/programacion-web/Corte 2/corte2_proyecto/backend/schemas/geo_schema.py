"""
schemas/geo_schema.py
Schemas para países y ciudades.
"""

from pydantic import BaseModel


class PaisRespuesta(BaseModel):
    id: str
    nombre: str


class CiudadRespuesta(BaseModel):
    id: str
    nombre: str
    pais_id: str
