from fastapi import FastAPI, HTTPException, status
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime
import uvicorn

app = FastAPI(
    title="API de Recetas",
    description="API REST para gestionar recetas de cocina",
    version="1.0.0"
)

# Modelos
class RecetaCreate(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    ingredientes: List[str]
    equipo_base: List[str]
    instrucciones: List[str]
    tiempo_preparacion: int
    dificultad: str = "media"

class RecetaResponse(BaseModel):
    id: int
    mensaje: str
    nombre: str
    equipo_base: List[str]
    creado_en: str
    actualizado_en: str

# Base de datos en memoria (simplificada)
recetas_db = {
    100: {
        "id": 100,
        "nombre": "Pollo a la plancha",
        "descripcion": "Pollo jugoso cocinado a la plancha",
        "ingredientes": ["Pechuga de pollo", "Aceite de oliva", "Sal", "Pimienta"],
        "equipo_base": ["Sartén de teflón", "Cuchillo de chef", "Espátula", "Pinzas"],
        "instrucciones": ["Sazonar el pollo", "Calentar la sartén", "Cocinar 6 minutos por lado"],
        "tiempo_preparacion": 20,
        "dificultad": "baja",
        "creado_en": "2024-01-01T10:00:00",
        "actualizado_en": "2024-01-01T10:00:00"
    }
}

# Endpoints
@app.get("/")
def raiz():
    return {
        "mensaje": "API de Recetas",
        "version": "1.0.0",
        "endpoints": {
            "GET_receta": "/recetas/{id}",
            "POST_receta": "/recetas",
            "GET_todas": "/recetas"
        }
    }

@app.get("/recetas/{receta_id}", response_model=RecetaResponse)
def obtener_receta(receta_id: int):
    if receta_id not in recetas_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "Receta no encontrada",
                "mensaje": f"La receta con ID {receta_id} no existe"
            }
        )
    
    receta = recetas_db[receta_id]
    
    return {
        "id": receta_id,
        "mensaje": f"Consultando la receta {receta_id}",
        "nombre": receta["nombre"],
        "equipo_base": receta["equipo_base"],
        "creado_en": receta["creado_en"],
        "actualizado_en": receta["actualizado_en"]
    }

@app.post("/recetas", response_model=RecetaResponse, status_code=status.HTTP_201_CREATED)
def crear_receta(receta: RecetaCreate):
    nuevo_id = max(recetas_db.keys(), default=99) + 1
    
    recetas_db[nuevo_id] = {
        "id": nuevo_id,
        **receta.dict(),
        "creado_en": datetime.now().isoformat(),
        "actualizado_en": datetime.now().isoformat()
    }
    
    return {
        "id": nuevo_id,
        "mensaje": f"Consultando la receta {nuevo_id}",
        "nombre": receta.nombre,
        "equipo_base": receta.equipo_base,
        "creado_en": recetas_db[nuevo_id]["creado_en"],
        "actualizado_en": recetas_db[nuevo_id]["actualizado_en"]
    }

@app.get("/recetas", response_model=dict)
def listar_recetas(skip: int = 0, limit: int = 10):
    resultado = {}
    recetas_lista = list(recetas_db.items())[skip:skip + limit]
    
    for receta_id, receta in recetas_lista:
        resultado[receta_id] = {
            "mensaje": f"Consultando la receta {receta_id}",
            "nombre": receta["nombre"],
            "equipo_base": receta["equipo_base"]
        }
    
    return {
        "total": len(recetas_db),
        "skip": skip,
        "limit": limit,
        "recetas": resultado
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )