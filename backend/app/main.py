from fastapi import FastAPI

from app.db import Base, engine
from app.routers import products, contact

Base.metadata.create_all(engine)

app = FastAPI()

app.include_router(products.router)
app.include_router(contact.router)

@app.get("/")
def saludar():
    return {
        "mensaje": "Hola Frutillanos"
    }
    
@app.get("/health")
def check_health() -> dict[str, str]:
    return {"status": "ok"}
