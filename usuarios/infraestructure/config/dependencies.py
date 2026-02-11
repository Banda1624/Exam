from infrastructure.persistence.repositories.in_memory_receta_repository import InMemoryRecetaRepository
from application.use_cases.obtener_receta_use_case import ObtenerRecetaUseCase
from domain.repositories.receta_repository_interface import RecetaRepositoryInterface

# Instancia del repositorio (Singleton)
_receta_repository = InMemoryRecetaRepository()

def get_receta_repository() -> RecetaRepositoryInterface:
    return _receta_repository

def get_obtener_receta_use_case() -> ObtenerRecetaUseCase:
    return ObtenerRecetaUseCase(get_receta_repository())