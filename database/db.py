from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from src.config import settings


async_engine = create_async_engine(
    url=settings.database_url_asyncpg
)

async_session_factory = async_sessionmaker(async_engine)


class Base(DeclarativeBase):
    pass


async def get_session():
    async with async_session_factory() as session:
        yield session