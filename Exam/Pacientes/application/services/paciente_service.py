from typing import List, Optional
from domain.entities.pedido import Pedido, ItemPedido, EstadoPedido
from application.ports.pedido_repository import PedidoRepository


class PedidoService:
    
    def __init__(self, pedido_repository: PedidoRepository):
        self.pedido_repository = pedido_repository
    
    def crear_pedido(self, idusuario: int, direccion_entrega: str, items: List[dict]) -> Pedido:
        # Convertir items a objetos ItemPedido
        item_objects = []
        for item in items:
            item_obj = ItemPedido(
                nombre_producto=item["nombre_producto"],
                cantidad=item["cantidad"],
                precio_unitario=item["precio_unitario"]
            )
            item_objects.append(item_obj)
        
        # Crear pedido
        pedido = Pedido(
            idusuario=idusuario,
            direccion_entrega=direccion_entrega,
            items=item_objects,
            estado=EstadoPedido.PENDIENTE
        )
        
        return self.pedido_repository.save(pedido)
    
    def obtener_pedido(self, pedido_id: int) -> Optional[Pedido]:
        return self.pedido_repository.find_by_id(pedido_id)
    
    def obtener_todos_pedidos(self) -> List[Pedido]:
        return self.pedido_repository.find_all()
    
    def obtener_pedidos_por_usuario(self, usuario_id: int) -> List[Pedido]:
        return self.pedido_repository.find_by_usuario(usuario_id)
    
    def actualizar_estado_pedido(self, pedido_id: int, estado: EstadoPedido) -> Optional[Pedido]:
        return self.pedido_repository.update_estado(pedido_id, estado)
    
    def actualizar_pedido(self, pedido_id: int, direccion_entrega: Optional[str] = None,
                         items: Optional[List[dict]] = None) -> Optional[Pedido]:
        pedido = self.pedido_repository.find_by_id(pedido_id)
        
        if not pedido:
            return None
        
        if direccion_entrega:
            pedido.direccion_entrega = direccion_entrega
        
        if items:
            # Actualizar items
            item_objects = []
            for item in items:
                item_obj = ItemPedido(
                    id_item=item.get("id_item"),
                    nombre_producto=item["nombre_producto"],
                    cantidad=item["cantidad"],
                    precio_unitario=item["precio_unitario"]
                )
                item_objects.append(item_obj)
            pedido.items = item_objects
        
        return self.pedido_repository.update(pedido)
    
    def eliminar_pedido(self, pedido_id: int) -> bool:
        return self.pedido_repository.delete(pedido_id)