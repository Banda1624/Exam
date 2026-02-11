from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from application.use_cases.obtener_receta_use_case import ObtenerRecetaUseCase
from application.use_cases.crear_receta_use_case import CrearRecetaUseCase
from application.dtos.receta_dto import RecetaCreateDTO, RecetaResponseDTO, RecetaUpdateDTO
from infrastructure.config.dependencies import get_receta_repository

router = APIRouter(prefix="/recetas", tags=["Recetas"])

@router.get(
    "/{receta_id}",
    response_model=RecetaResponseDTO,
    summary="Obtener receta por ID"
)
def obtener_receta(
    receta_id: int,
    use_case: ObtenerRecetaUseCase = Depends(ObtenerRecetaUseCase)
):
    """
    Consulta una receta específica por su ID.
    
    - **receta_id**: ID numérico de la receta (ej: 100, 101)
    
    Devuelve el formato exacto solicitado:
    - **mensaje**: "Consultando la receta {id}"
    - **equipo_base**: Lista de utensilios necesarios
    """
    receta = use_case.ejecutar(receta_id)
    
    if not receta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "Receta no encontrada",
                "mensaje": f"La receta con ID {receta_id} no existe en nuestro sistema"
            }
        )
    
    return receta

@router.post(
    "/",
    response_model=RecetaResponseDTO,
    status_code=status.HTTP_201_CREATED,
    summary="Crear nueva receta"
)
def crear_receta(
    receta_dto: RecetaCreateDTO,
    use_case: CrearRecetaUseCase = Depends(CrearRecetaUseCase)
):
    """
    Crea una nueva receta en el sistema.
    """
    return use_case.ejecutar(receta_dto)

@router.get("/", response_model=List[RecetaResponseDTO])
def listar_recetas(
    use_case: ObtenerRecetaUseCase = Depends(ObtenerRecetaUseCase)
):
    """
    Lista todas las recetas disponibles.
    """
    # Implementar según necesidad
    pass