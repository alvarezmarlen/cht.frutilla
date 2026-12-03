from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def saludar():
    return {
        "mensaje": "Hola Frutillanos"
    }
    
@app.get("/health")
def check_health() -> dict[str, str]:
    return {"status": "ok"}
