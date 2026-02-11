from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class RecetaCreateDTO(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    ingredientes: List[str]
    equipo_base: List[str]
    instrucciones: List[str]
    tiempo_preparacion: int
    dificultad: str = "media"

class RecetaUpdateDTO(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    ingredientes: Optional[List[str]] = None
    equipo_base: Optional[List[str]] = None
    instrucciones: Optional[List[str]] = None
    tiempo_preparacion: Optional[int] = None
    dificultad: Optional[str] = None

class RecetaResponseDTO(BaseModel):
    id: int
    mensaje: str
    nombre: str
    equipo_base: List[str]
    creado_en: str
    actualizado_en: str
    
    class Config:
        from_attributes = True