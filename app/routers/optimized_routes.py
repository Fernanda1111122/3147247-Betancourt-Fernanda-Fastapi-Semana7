from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.db import get_session
from app.models.user import User
import time

router = APIRouter()

# Diccionario que simula Redis
cache = {}
cache_expire = {}

# Crear usuario
@router.post("/usuarios/")
async def crear_usuario(nombre: str, email: str, contraseña: str, db: AsyncSession = Depends(get_session)):
    nuevo_usuario = User(nombre=nombre, email=email, contraseña=contraseña)
    db.add(nuevo_usuario)
    await db.commit()
    await db.refresh(nuevo_usuario)

    # limpiar cache
    if "usuarios_cache" in cache:
        del cache["usuarios_cache"]

    return {"msg": "Usuario creado", "usuario": nuevo_usuario.nombre}

# Listar usuarios con cache simulado
@router.get("/usuarios/")
async def listar_usuarios(db: AsyncSession = Depends(get_session)):
    # si hay cache válido, devolverlo
    if "usuarios_cache" in cache and cache_expire.get("usuarios_cache", 0) > time.time():
        print("⚡ Respuesta desde cache simulado")
        return cache["usuarios_cache"]

    # si no hay cache, consultar base de datos
    result = await db.execute(select(User))
    usuarios = result.scalars().all()

    usuarios_json = [
        {"id": u.id, "nombre": u.nombre, "email": u.email, "contraseña": u.contraseña}
        for u in usuarios
    ]

    # guardar en cache por 30 segundos
    cache["usuarios_cache"] = usuarios_json
    cache_expire["usuarios_cache"] = time.time() + 30

    print("✅ Respuesta desde base de datos y guardada en cache simulado")
    return usuarios_json
