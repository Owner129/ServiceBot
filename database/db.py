import asyncpg
from config import settings


async def connect():

    conn = await asyncpg.connect(
        host=settings.DB_HOST,
        user=settings.DB_USER,
        password=settings.DB_PASSWORD,
        database=settings.DB_NAME
    )

    return conn