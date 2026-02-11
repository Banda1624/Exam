from fastapi import APIRouter, HTTPException, Depends
from typing import List
from infrastructure.api.models import (
    PedidoCreate, PedidoUpdate, PedidoResponse, 
    EstadoPedidoUpdate, ItemPedidoResponse
)
from application.services.pedido_service import PedidoService
from infrastructure.adapters.pedido_repository_impl import PedidoRepositoryImpl
from domain.entities.pedido import EstadoPedido

router = APIRouter(prefix="/pedidos", tags=["pedidos"])

# Dependency
def get_pedido_service():
    repository = PedidoRepositoryImpl()
    return PedidoService(repository)


@router.post("/", response_model=PedidoResponse, status_code=201)
def crear_pedido(
    pedido_data: PedidoCreate,
    service: PedidoService = Depends(get_pedido_service)
):
    try:
        pedido = service.crear_pedido(
            idusuario=pedido_data.idusuario,
            direccion_entrega=pedido_data.direccion_entrega,
            items=[item.dict() for item in pedido_data.items]
        )
        return pedido
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")


@router.get("/", response_model=List[PedidoResponse])
def obtener_pedidos(
    service: PedidoService = Depends(get_pedido_service)
):
    return service.obtener_todos_pedidos()


@router.get("/{pedido_id}", response_model=PedidoResponse)
def obtener_pedido(
    pedido_id: int,
    service: PedidoService = Depends(get_pedido_service)
):
    pedido = service.obtener_pedido(pedido_id)
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return pedido


@router.get("/usuario/{usuario_id}", response_model=List[PedidoResponse])
def obtener_pedidos_por_usuario(
    usuario_id: int,
    service: PedidoService = Depends(get_pedido_service)
):
    return service.obtener_pedidos_por_usuario(usuario_id)


@router.put("/{pedido_id}", response_model=PedidoResponse)
def actualizar_pedido(
    pedido_id: int,
    pedido_data: PedidoUpdate,
    service: PedidoService = Depends(get_pedido_service)
):
    try:
        items = None
        if pedido_data.items:
            items = [item.dict() for item in pedido_data.items]
        
        pedido = service.actualizar_pedido(
            pedido_id=pedido_id,
            direccion_entrega=pedido_data.direccion_entrega,
            items=items
        )
        if not pedido:
            raise HTTPException(status_code=404, detail="Pedido no encontrado")
        return pedido
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.patch("/{pedido_id}/estado", response_model=PedidoResponse)
def actualizar_estado_pedido(
    pedido_id: int,
    estado_data: EstadoPedidoUpdate,
    service: PedidoService = Depends(get_pedido_service)
):
    pedido = service.actualizar_estado_pedido(
        pedido_id=pedido_id,
        estado=estado_data.estado
    )
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return pedido


@router.delete("/{pedido_id}", status_code=204)
def eliminar_pedido(
    pedido_id: int,
    service: PedidoService = Depends(get_pedido_service)
):
    success = service.eliminar_pedido(pedido_id)
    if not success:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return None