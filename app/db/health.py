import asyncio

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.db.session import engine

DATABASE_HEALTH_TIMEOUT_SECONDS = 2.0


async def check_database_health() -> bool:
    try:
        async with asyncio.timeout(DATABASE_HEALTH_TIMEOUT_SECONDS):
            async with engine.connect() as connection:
                await connection.execute(text("SELECT 1"))
    except (SQLAlchemyError, TimeoutError):
        return False

    return True
