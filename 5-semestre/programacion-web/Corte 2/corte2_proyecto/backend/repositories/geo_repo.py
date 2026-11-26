"""
repositories/geo_repo.py
Acceso a datos de países y ciudades en MongoDB.
"""

from bson import ObjectId
from database.connection import get_db


class GeoRepository:

    def __init__(self) -> None:
        db = get_db()
        self._paises   = db["paises"]
        self._ciudades = db["ciudades"]

    @staticmethod
    def _doc(d: dict) -> dict:
        d["id"] = str(d.pop("_id"))
        if d.get("pais_id"):
            d["pais_id"] = str(d["pais_id"])
        return d

    def listar_paises(self) -> list[dict]:
        return [self._doc(p) for p in self._paises.find({}, sort=[("nombre", 1)])]

    def listar_ciudades_por_pais(self, pais_id: str) -> list[dict]:
        try:
            oid = ObjectId(pais_id)
        except Exception:
            return []
        return [
            self._doc(c)
            for c in self._ciudades.find({"pais_id": oid}, sort=[("nombre", 1)])
        ]
