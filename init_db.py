import asyncio
from app.db import engine
from app.models.user import Base

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        print("✅ Base de datos creada con la tabla usuarios")

if __name__ == "__main__":
    asyncio.run(init_db())
