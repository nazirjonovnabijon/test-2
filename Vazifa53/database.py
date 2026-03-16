from sqlalchemy.ext.asyncio import async_sessionmaker , create_async_engine
from sqlalchemy.orm import DeclarativeBase 
import os

DB_URL = "sqlite+aiosqlite:///./main.db"

engine = create_async_engine(DB_URL)

LocalSession = async_sessionmaker(engine)

class Base(DeclarativeBase):
    pass

async def get_db():

    async with LocalSession() as db:
        yield db

MEDIA_DIR = "media"
os.makedirs(MEDIA_DIR , exist_ok=True)

