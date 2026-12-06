from fastapi import FastAPI
from app.db import Base, engine
from app.models import product, contact_message

Base.metadata.create_all(engine)

app = FastAPI()

@app.get("/")
def saludar():
    return {
        "mensaje": "Hola Frutillanos"
    }
    
@app.get("/health")
def check_health() -> dict[str, str]:
    return {"status": "ok"}
