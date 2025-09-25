from fastapi import FastAPI
from app.routers import usuarios
import logging

# Configuración logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="API - Usuarios - Estudio de Yoga Equilibio")

# Incluir router de usuarios
app.include_router(usuarios.router, prefix="/api", tags=["usuarios"])

@app.get("/")
def root():
    return {"msg": "API Tipo C (Usuarios) con cache simulado tipo Redis"}
