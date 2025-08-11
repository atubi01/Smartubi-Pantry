import os
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

load_dotenv()

def _to_async_url(url: str) -> str:
    if url.startswith("postgresql://"):
        return "postgresql+psycopg://" + url[len("postgresql://"):]
    if url.startswith("postgres://"):
        return "postgresql+psycopg://" + url[len("postgresql://"):]
    if url.startswith("sqlite:///"):
        return "sqlite+aiosqlite:///" + url[len("sqlite://"):]
    return url

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./local.db")
ASYNC_DATABASE_URL = _to_async_url(DATABASE_URL)

engine = create_async_engine(ASYNC_DATABASE_URL, echo=False, future=True)
async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def init_db():
    from app.models.base import Base
    # Import models so they are discovered by SQLAlchemy
    from app.models import Item, Kit, KitItemLink
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
