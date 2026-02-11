from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional
from domain.entities.pedido import EstadoPedido


class ItemPedidoCreate(BaseModel):
    nombre_producto: str
    cantidad: int = 1
    precio_unitario: float


class ItemPedidoResponse(BaseModel):
    id_item: Optional[int] = None
    nombre_producto: str
    cantidad: int
    precio_unitario: float
    subtotal: float


class PedidoCreate(BaseModel):
    idusuario: int
    direccion_entrega: str
    items: List[ItemPedidoCreate]


class PedidoUpdate(BaseModel):
    direccion_entrega: Optional[str] = None
    items: Optional[List[ItemPedidoCreate]] = None


class EstadoPedidoUpdate(BaseModel):
    estado: EstadoPedido


class PedidoResponse(BaseModel):
    idpedido: int
    idusuario: int
    fecha_pedido: datetime
    estado: EstadoPedido
    total: float
    direccion_entrega: str
    items: List[ItemPedidoResponse]
    
    class Config:
        from_attributes = True