from sqlalchemy.orm import Mapped , mapped_column 
from sqlalchemy import ForeignKey , String

from typing import Optional

from database import Base


class Genre(Base):
    __tablename__ = 'genre'
    
    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String(100))


class Movies(Base):
    __tablename__ = 'movies'

    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String(150))

    image : Mapped[Optional[str]] 
    video : Mapped[Optional[str]]

