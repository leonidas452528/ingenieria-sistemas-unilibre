"""
repositories/estudiante_repo.py
Capa de acceso a datos. Solo operaciones MongoDB, sin lógica de negocio.
"""

from __future__ import annotations
from typing import Optional
from datetime import datetime, timezone

from bson import ObjectId
from database.connection import get_db


# Campos por los que se permite ordenar
_CAMPOS_ORDEN = {"id", "nombre", "email", "creado_en"}


class EstudianteRepository:

    def __init__(self) -> None:
        db = get_db()
        self._col = db["estudiantes"]

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _to_oid(val: Optional[str]) -> Optional[ObjectId]:
        if not val:
            return None
        try:
            return ObjectId(val)
        except Exception:
            return None

    @staticmethod
    def _to_dict(doc: dict) -> dict:
        doc["id"] = str(doc.pop("_id"))
        if doc.get("pais_id"):
            doc["pais_id"] = str(doc["pais_id"])
        if doc.get("ciudad_id"):
            doc["ciudad_id"] = str(doc["ciudad_id"])
        return doc

    def _pipeline_lookup(self) -> list[dict]:
        return [
            {"$lookup": {
                "from": "paises",
                "localField": "pais_id",
                "foreignField": "_id",
                "as": "_p",
            }},
            {"$lookup": {
                "from": "ciudades",
                "localField": "ciudad_id",
                "foreignField": "_id",
                "as": "_c",
            }},
            {"$addFields": {
                "pais_nombre":   {"$arrayElemAt": ["$_p.nombre", 0]},
                "ciudad_nombre": {"$arrayElemAt": ["$_c.nombre", 0]},
            }},
            {"$project": {"_p": 0, "_c": 0}},
        ]

    # ------------------------------------------------------------------
    # READ
    # ------------------------------------------------------------------

    def contar(self, busqueda: Optional[str] = None) -> int:
        filtro = {}
        if busqueda:
            filtro = {"$or": [
                {"nombre": {"$regex": busqueda, "$options": "i"}},
                {"email":  {"$regex": busqueda, "$options": "i"}},
            ]}
        return self._col.count_documents(filtro)

    def listar(
        self,
        offset: int = 0,
        limite: int = 10,
        busqueda: Optional[str] = None,
        orden: str = "id",
        direccion: str = "ASC",
    ) -> list[dict]:
        if orden not in _CAMPOS_ORDEN:
            orden = "id"
        campo_mongo = "_id" if orden == "id" else orden
        dir_val = 1 if direccion.upper() == "ASC" else -1

        pipeline: list[dict] = []
        if busqueda:
            pipeline.append({"$match": {"$or": [
                {"nombre": {"$regex": busqueda, "$options": "i"}},
                {"email":  {"$regex": busqueda, "$options": "i"}},
            ]}})

        pipeline += self._pipeline_lookup()
        pipeline += [
            {"$sort":  {campo_mongo: dir_val}},
            {"$skip":  offset},
            {"$limit": limite},
        ]

        return [self._to_dict(d) for d in self._col.aggregate(pipeline)]

    def obtener_por_id(self, estudiante_id: str) -> Optional[dict]:
        oid = self._to_oid(estudiante_id)
        if not oid:
            return None

        pipeline = [{"$match": {"_id": oid}}] + self._pipeline_lookup()
        docs = list(self._col.aggregate(pipeline))
        return self._to_dict(docs[0]) if docs else None

    # ------------------------------------------------------------------
    # CREATE
    # ------------------------------------------------------------------

    def crear(self, datos: dict) -> str:
        datos["pais_id"]   = self._to_oid(datos.get("pais_id"))
        datos["ciudad_id"] = self._to_oid(datos.get("ciudad_id"))
        datos.setdefault("foto", None)
        datos["creado_en"] = datetime.now(timezone.utc)
        result = self._col.insert_one(datos)
        return str(result.inserted_id)

    # ------------------------------------------------------------------
    # UPDATE
    # ------------------------------------------------------------------

    def actualizar(self, estudiante_id: str, campos: dict) -> bool:
        oid = self._to_oid(estudiante_id)
        if not oid:
            return False
        if "pais_id" in campos:
            campos["pais_id"] = self._to_oid(campos["pais_id"])
        if "ciudad_id" in campos:
            campos["ciudad_id"] = self._to_oid(campos["ciudad_id"])
        result = self._col.update_one({"_id": oid}, {"$set": campos})
        return result.modified_count > 0

    def actualizar_foto(self, estudiante_id: str, ruta_foto: str) -> bool:
        oid = self._to_oid(estudiante_id)
        if not oid:
            return False
        result = self._col.update_one({"_id": oid}, {"$set": {"foto": ruta_foto}})
        return result.modified_count > 0

    def limpiar_foto(self, estudiante_id: str) -> bool:
        oid = self._to_oid(estudiante_id)
        if not oid:
            return False
        result = self._col.update_one({"_id": oid}, {"$set": {"foto": None}})
        return result.modified_count > 0

    # ------------------------------------------------------------------
    # DELETE
    # ------------------------------------------------------------------

    def eliminar(self, estudiante_id: str) -> bool:
        oid = self._to_oid(estudiante_id)
        if not oid:
            return False
        result = self._col.delete_one({"_id": oid})
        return result.deleted_count > 0
