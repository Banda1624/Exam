from abc import ABC, abstractmethod
from typing import List, Optional
from domain.entities.pedido import Pedido


class PedidoRepository(ABC):
    
    @abstractmethod
    def save(self, pedido: Pedido) -> Pedido:
        pass
    
    @abstractmethod
    def find_by_id(self, pedido_id: int) -> Optional[Pedido]:
        pass
    
    @abstractmethod
    def find_all(self) -> List[Pedido]:
        pass
    
    @abstractmethod
    def find_by_usuario(self, usuario_id: int) -> List[Pedido]:
        pass
    
    @abstractmethod
    def update(self, pedido: Pedido) -> Optional[Pedido]:
        pass
    
    @abstractmethod
    def delete(self, pedido_id: int) -> bool:
        pass
    
    @abstractmethod
    def update_estado(self, pedido_id: int, estado: str) -> Optional[Pedido]:
        pass