from abc import ABC, abstractmethod
from typing import List, Optional
from domain.entities.receta import Receta

class RecetaRepositoryInterface(ABC):
    @abstractmethod
    def guardar(self, receta: Receta) -> Receta:
        pass
    
    @abstractmethod
    def buscar_por_id(self, receta_id: int) -> Optional[Receta]:
        pass
    
    @abstractmethod
    def buscar_todas(self) -> List[Receta]:
        pass
    
    @abstractmethod
    def buscar_por_nombre(self, nombre: str) -> List[Receta]:
        pass
    
    @abstractmethod
    def eliminar(self, receta_id: int) -> bool:
        pass
    
    @abstractmethod
    def actualizar(self, receta: Receta) -> Receta:
        pass