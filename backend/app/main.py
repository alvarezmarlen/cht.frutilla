import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.db import Base, engine
from app.routers import products, contact, uploads

Base.metadata.create_all(engine)

app = FastAPI()

os.makedirs("app/uploads/products", exist_ok=True)

app.include_router(products.router)
app.include_router(contact.router)
app.include_router(uploads.router)

app.mount("/uploads", StaticFiles(directory="app/uploads"), name="uploads")


@app.get("/")
def saludar():
    return {
        "mensaje": "Hola Frutillanos"
    }
    
@app.get("/health")
def check_health() -> dict[str, str]:
    return {"status": "ok"}
