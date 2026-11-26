"""
routers/geo.py
Endpoints para países y ciudades (SELECT cascada).
"""

from fastapi import APIRouter
from services.geo_service import GeoService
from schemas.geo_schema import PaisRespuesta, CiudadRespuesta

router = APIRouter(prefix="/api/geo", tags=["Geografía"])
_svc = GeoService()


@router.get("/paises", response_model=list[PaisRespuesta])
def paises():
    """Retorna todos los países."""
    return _svc.listar_paises()


@router.get("/ciudades/{pais_id}", response_model=list[CiudadRespuesta])
def ciudades(pais_id: str):
    """Retorna las ciudades de un país."""
    return _svc.listar_ciudades(pais_id)
