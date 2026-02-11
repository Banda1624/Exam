from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List
from enum import Enum


class EstadoPedido(str, Enum):
    PENDIENTE = "pendiente"
    PREPARACION = "en_preparacion"
    LISTO = "listo"
    ENTREGADO = "entregado"
    CANCELADO = "cancelado"


@dataclass
class ItemPedido:
    id_item: Optional[int] = None
    id_pedido: Optional[int] = None
    nombre_producto: str = ""
    cantidad: int = 1
    precio_unitario: float = 0.0
    subtotal: float = 0.0
    
    def __post_init__(self):
        if self.subtotal == 0 and self.precio_unitario > 0:
            self.subtotal = self.cantidad * self.precio_unitario


@dataclass
class Pedido:
    idpedido: Optional[int] = None
    idusuario: int = 0
    fecha_pedido: Optional[datetime] = None
    estado: EstadoPedido = EstadoPedido.PENDIENTE
    total: float = 0.0
    direccion_entrega: str = ""
    items: List[ItemPedido] = None
    
    def __post_init__(self):
        if self.fecha_pedido is None:
            self.fecha_pedido = datetime.now()
        if self.items is None:
            self.items = []
        if self.total == 0 and self.items:
            self.total = sum(item.subtotal for item in self.items)
            