"""
services/estudiante_service.py
Lógica de negocio: orquesta repositorios y valida reglas.
"""

from __future__ import annotations
from typing import Optional
from fastapi import HTTPException, status

from repositories.estudiante_repo import EstudianteRepository
from schemas.estudiante_schema import (
    EstudianteCrear,
    EstudianteActualizar,
    EstudianteRespuesta,
    PaginaEstudiantes,
)


class EstudianteService:
    def __init__(self) -> None:
        self._repo = EstudianteRepository()

    # ------------------------------------------------------------------
    # Listar con paginación
    # ------------------------------------------------------------------

    def listar_paginado(
        self,
        pagina: int = 1,
        por_pagina: int = 10,
        busqueda: Optional[str] = None,
        orden: str = "id",
        direccion: str = "ASC",
    ) -> PaginaEstudiantes:
        if pagina < 1:
            pagina = 1
        if por_pagina < 1 or por_pagina > 100:
            por_pagina = 10

        total = self._repo.contar(busqueda)
        import math
        total_paginas = max(1, math.ceil(total / por_pagina))
        if pagina > total_paginas:
            pagina = total_paginas

        offset = (pagina - 1) * por_pagina
        filas = self._repo.listar(offset, por_pagina, busqueda, orden, direccion)
        datos = [EstudianteRespuesta(**f) for f in filas]

        return PaginaEstudiantes(
            total=total,
            pagina=pagina,
            por_pagina=por_pagina,
            total_paginas=total_paginas,
            datos=datos,
        )

    # ------------------------------------------------------------------
    # Obtener uno
    # ------------------------------------------------------------------

    def obtener(self, estudiante_id: str) -> EstudianteRespuesta:
        fila = self._repo.obtener_por_id(estudiante_id)
        if not fila:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Estudiante {estudiante_id} no encontrado",
            )
        return EstudianteRespuesta(**fila)

    # ------------------------------------------------------------------
    # Crear
    # ------------------------------------------------------------------

    def crear(self, datos: EstudianteCrear) -> EstudianteRespuesta:
        nuevo_id = self._repo.crear(datos.model_dump())
        return self.obtener(nuevo_id)

    # ------------------------------------------------------------------
    # Actualizar
    # ------------------------------------------------------------------

    def actualizar(
        self, estudiante_id: str, datos: EstudianteActualizar
    ) -> EstudianteRespuesta:
        self.obtener(estudiante_id)  # lanza 404 si no existe
        campos = {k: v for k, v in datos.model_dump().items() if v is not None}
        if campos:
            self._repo.actualizar(estudiante_id, campos)
        return self.obtener(estudiante_id)

    # ------------------------------------------------------------------
    # Actualizar foto
    # ------------------------------------------------------------------

    def actualizar_foto(self, estudiante_id: str, ruta: str) -> EstudianteRespuesta:
        self.obtener(estudiante_id)
        self._repo.actualizar_foto(estudiante_id, ruta)
        return self.obtener(estudiante_id)

    # ------------------------------------------------------------------
    # Eliminar foto
    # ------------------------------------------------------------------

    def eliminar_foto(self, estudiante_id: str) -> EstudianteRespuesta:
        estudiante = self.obtener(estudiante_id)
        if estudiante.foto:
            from utils.upload import eliminar_foto as _del_archivo
            _del_archivo(estudiante.foto)
        self._repo.limpiar_foto(estudiante_id)
        return self.obtener(estudiante_id)

    # ------------------------------------------------------------------
    # Eliminar
    # ------------------------------------------------------------------

    def eliminar(self, estudiante_id: str) -> dict:
        self.obtener(estudiante_id)
        self._repo.eliminar(estudiante_id)
        return {"mensaje": f"Estudiante {estudiante_id} eliminado correctamente"}
