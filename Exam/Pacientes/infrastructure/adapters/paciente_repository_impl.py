from typing import List, Optional
from sqlalchemy.orm import Session, joinedload
from infrastructure.database import SessionLocal, PedidoDB, ItemPedidoDB, EstadoPedidoDB
from domain.entities.pedido import Pedido, ItemPedido, EstadoPedido
from application.ports.pedido_repository import PedidoRepository


class PedidoRepositoryImpl(PedidoRepository):
    
    def __init__(self):
        self.db: Session = SessionLocal()
    
    def _to_entity(self, db_pedido: PedidoDB) -> Pedido:
        items = [
            ItemPedido(
                id_item=item.id_item,
                id_pedido=item.id_pedido,
                nombre_producto=item.nombre_producto,
                cantidad=item.cantidad,
                precio_unitario=item.precio_unitario,
                subtotal=item.subtotal
            )
            for item in db_pedido.items
        ]
        
        return Pedido(
            idpedido=db_pedido.idpedido,
            idusuario=db_pedido.idusuario,
            fecha_pedido=db_pedido.fecha_pedido,
            estado=EstadoPedido(db_pedido.estado.value),
            total=db_pedido.total,
            direccion_entrega=db_pedido.direccion_entrega,
            items=items
        )
    
    def _to_db(self, pedido: Pedido) -> PedidoDB:
        db_pedido = PedidoDB(
            idpedido=pedido.idpedido,
            idusuario=pedido.idusuario,
            fecha_pedido=pedido.fecha_pedido,
            estado=EstadoPedidoDB(pedido.estado.value),
            total=pedido.total,
            direccion_entrega=pedido.direccion_entrega
        )
        
        # Agregar items
        for item in pedido.items:
            db_item = ItemPedidoDB(
                id_item=item.id_item,
                nombre_producto=item.nombre_producto,
                cantidad=item.cantidad,
                precio_unitario=item.precio_unitario,
                subtotal=item.subtotal
            )
            db_pedido.items.append(db_item)
        
        return db_pedido
    
    def save(self, pedido: Pedido) -> Pedido:
        db_pedido = self._to_db(pedido)
        self.db.add(db_pedido)
        self.db.commit()
        self.db.refresh(db_pedido)
        return self._to_entity(db_pedido)
    
    def find_by_id(self, pedido_id: int) -> Optional[Pedido]:
        db_pedido = self.db.query(PedidoDB).options(
            joinedload(PedidoDB.items)
        ).filter(
            PedidoDB.idpedido == pedido_id
        ).first()
        
        if db_pedido:
            return self._to_entity(db_pedido)
        return None
    
    def find_all(self) -> List[Pedido]:
        db_pedidos = self.db.query(PedidoDB).options(
            joinedload(PedidoDB.items)
        ).all()
        
        return [self._to_entity(p) for p in db_pedidos]
    
    def find_by_usuario(self, usuario_id: int) -> List[Pedido]:
        db_pedidos = self.db.query(PedidoDB).options(
            joinedload(PedidoDB.items)
        ).filter(
            PedidoDB.idusuario == usuario_id
        ).all()
        
        return [self._to_entity(p) for p in db_pedidos]
    
    def update(self, pedido: Pedido) -> Optional[Pedido]:
        db_pedido = self.db.query(PedidoDB).options(
            joinedload(PedidoDB.items)
        ).filter(
            PedidoDB.idpedido == pedido.idpedido
        ).first()
        
        if db_pedido:
            # Actualizar datos básicos
            db_pedido.idusuario = pedido.idusuario
            db_pedido.direccion_entrega = pedido.direccion_entrega
            db_pedido.total = pedido.total
            
            # Actualizar items
            db_pedido.items.clear()
            for item in pedido.items:
                db_item = ItemPedidoDB(
                    nombre_producto=item.nombre_producto,
                    cantidad=item.cantidad,
                    precio_unitario=item.precio_unitario,
                    subtotal=item.subtotal
                )
                db_pedido.items.append(db_item)
            
            self.db.commit()
            self.db.refresh(db_pedido)
            return self._to_entity(db_pedido)
        return None
    
    def delete(self, pedido_id: int) -> bool:
        db_pedido = self.db.query(PedidoDB).filter(
            PedidoDB.idpedido == pedido_id
        ).first()
        
        if db_pedido:
            self.db.delete(db_pedido)
            self.db.commit()
            return True
        return False
    
    def update_estado(self, pedido_id: int, estado: EstadoPedido) -> Optional[Pedido]:
        db_pedido = self.db.query(PedidoDB).options(
            joinedload(PedidoDB.items)
        ).filter(
            PedidoDB.idpedido == pedido_id
        ).first()
        
        if db_pedido:
            db_pedido.estado = EstadoPedidoDB(estado.value)
            self.db.commit()
            self.db.refresh(db_pedido)
            return self._to_entity(db_pedido)
        return None