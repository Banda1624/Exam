from dataclasses import dataclass
from datetime import datetime
from typing import List
from domain.value_objects import Dificultad

@dataclass
class Receta:
    id: int
    nombre: str
    descripcion: str
    ingredientes: List[str]
    equipo_base: List[str]
    instrucciones: List[str]
    tiempo_preparacion: int  # en minutos
    dificultad: Dificultad
    creado_en: datetime
    actualizado_en: datetime
    
    def actualizar_equipo(self, nuevo_equipo: List[str]):
        self.equipo_base = nuevo_equipo
        self.actualizado_en = datetime.now()
    
    def es_receta_rapida(self) -> bool:
        return self.tiempo_preparacion <= 30