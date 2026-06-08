from collections.abc import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
from database.database import SessionLocal

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    session : AsyncSession = SessionLocal()
    try:
        yield session
    finally:
        await session.close()