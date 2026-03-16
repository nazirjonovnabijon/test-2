from pydantic import BaseModel
from typing import Optional

class GenreCreate(BaseModel):
    
    name : str


class GenreResponse(GenreCreate):

    id : int

    class Config():
        from_attributes = True


class MoviesCreate(BaseModel):
    
    name : str


class MoviesResponse(MoviesCreate):

    id : int
    image : Optional[str] = None
    video : Optional[str] = None

    class Config():
        from_attributes = True