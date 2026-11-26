"""
services/geo_service.py
Lógica de negocio para países y ciudades.
"""

from repositories.geo_repo import GeoRepository
from schemas.geo_schema import PaisRespuesta, CiudadRespuesta


class GeoService:
    def __init__(self) -> None:
        self._repo = GeoRepository()

    def listar_paises(self) -> list[PaisRespuesta]:
        return [PaisRespuesta(**p) for p in self._repo.listar_paises()]

    def listar_ciudades(self, pais_id: str) -> list[CiudadRespuesta]:
        return [CiudadRespuesta(**c) for c in self._repo.listar_ciudades_por_pais(pais_id)]
