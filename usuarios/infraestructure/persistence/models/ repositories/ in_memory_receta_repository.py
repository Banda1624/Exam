from typing import List, Optional
from domain.entities.receta import Receta
from domain.repositories.receta_repository_interface import RecetaRepositoryInterface
from datetime import datetime

class InMemoryRecetaRepository(RecetaRepositoryInterface):
    def __init__(self):
        self._recetas = {}
        self._cargar_datos_iniciales()
    
    def _cargar_datos_iniciales(self):
        # Datos iniciales como en tu ejemplo
        self._recetas[100] = Receta(
            id=100,
            nombre="Pollo a la plancha",
            descripcion="Pollo jugoso cocinado a la plancha",
            ingredientes=["Pechuga de pollo", "Aceite de oliva", "Sal", "Pimienta"],
            equipo_base=["Sartén de teflón", "Cuchillo de chef", "Espátula", "Pinzas"],
            instrucciones=["Sazonar el pollo", "Calentar la sartén", "Cocinar 6 minutos por lado"],
            tiempo_preparacion=20,
            dificultad="baja",
            creado_en=datetime(2024, 1, 1, 10, 0, 0),
            actualizado_en=datetime(2024, 1, 1, 10, 0, 0)
        )
    
    def guardar(self, receta: Receta) -> Receta:
        self._recetas[receta.id] = receta
        return receta
    
    def buscar_por_id(self, receta_id: int) -> Optional[Receta]:
        return self._recetas.get(receta_id)
    
    def buscar_todas(self) -> List[Receta]:
        return list(self._recetas.values())
    
    def buscar_por_nombre(self, nombre: str) -> List[Receta]:
        return [
            receta for receta in self._recetas.values() 
            if nombre.lower() in receta.nombre.lower()
        ]
    
    def eliminar(self, receta_id: int) -> bool:
        if receta_id in self._recetas:
            del self._recetas[receta_id]
            return True
        return False
    
    def actualizar(self, receta: Receta) -> Receta:
        self._recetas[receta.id] = receta
        return receta