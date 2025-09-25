import json
from .redis_config import redis

async def get_cache(key: str):
    val = await redis.get(key)
    return json.loads(val) if val else None

async def set_cache(key: str, value, ttl: int = 300):
    await redis.set(key, json.dumps(value, default=str), ex=ttl)

async def invalidate_cache(keys: list[str]):
    if keys:
        await redis.delete(*keys)

# Estrategias Tipo C (Servicios de Usuario)
async def cache_user_profile(user_id: int, fetch_fn):
    key = f"user:{user_id}:profile"
    cached = await get_cache(key)
    if cached:
        return cached, True
    data = await fetch_fn()
    await set_cache(key, data, ttl=300)
    return data, False

async def cache_service(service_id: int, fetch_fn):
    key = f"service:{service_id}:details"
    cached = await get_cache(key)
    if cached:
        return cached, True
    data = await fetch_fn()
    await set_cache(key, data, ttl=120)
    return data, False
