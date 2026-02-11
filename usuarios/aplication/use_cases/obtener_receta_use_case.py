from typing import Optional
from domain.entities.receta import Receta
from domain.repositories.receta_repository_interface import RecetaRepositoryInterface
from application.dtos.receta_dto import RecetaResponseDTO

class ObtenerRecetaUseCase:
    def __init__(self, receta_repository: RecetaRepositoryInterface):
        self.receta_repository = receta_repository
    
    def ejecutar(self, receta_id: int) -> RecetaResponseDTO:
        receta = self.receta_repository.buscar_por_id(receta_id)
        
        if not receta:
            return None
        
        return RecetaResponseDTO(
            id=receta.id,
            mensaje=f"Consultando la receta {receta.id}",
            nombre=receta.nombre,
            equipo_base=receta.equipo_base,
            creado_en=receta.creado_en.isoformat(),
            actualizado_en=receta.actualizado_en.isoformat()
        )