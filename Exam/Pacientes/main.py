from fastapi import FastAPI
from infrastructure.api.routes import router as pedidos_router

app = FastAPI(
    title="Microservicio de Pedidos",
    description="API para gestión de pedidos del sistema de restaurante",
    version="1.0.0"
)

app.include_router(pedidos_router)

@app.get("/")
def root():
    return {"message": "Microservicio de Pedidos - Sistema Restaurante"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)