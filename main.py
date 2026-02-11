from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Quote API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

PRECIOS_BASE = {
    "Ventas": 500,
    "Ingeniería": 700,
    "Marketing": 450,
    "Recursos Humanos": 400,
    "Finanzas": 600,
}

PRECIO_DEFAULT = 350


def calcular_precio(edad: int, departamento: str) -> float:
    base = PRECIOS_BASE.get(departamento, PRECIO_DEFAULT)
    if edad < 25:
        factor = 0.8
    elif edad < 35:
        factor = 1.0
    elif edad < 45:
        factor = 1.2
    elif edad < 55:
        factor = 1.5
    else:
        factor = 1.8
    return round(base * factor, 2)


class QuoteRequest(BaseModel):
    edad: int
    departamento: str


class QuoteResponse(BaseModel):
    edad: int
    departamento: str
    precio: float


@app.post("/quote", response_model=QuoteResponse)
def get_quote(req: QuoteRequest):
    precio = calcular_precio(req.edad, req.departamento)
    return QuoteResponse(edad=req.edad, departamento=req.departamento, precio=precio)
