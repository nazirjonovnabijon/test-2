from fastapi import APIRouter , Depends , UploadFile
from database import get_db

import crud
from schemas import * 

from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(tags=["Genre"])

@router.post("/genres/" , response_model=GenreResponse)
async def post_genre(genre : GenreCreate , db : AsyncSession = Depends(get_db)):
    return await crud.create_genre(genre , db) 

@router.get("/genres/" , response_model=list[GenreResponse])
async def get_genres(db:AsyncSession = Depends(get_db)):
    return await crud.read_genres(db)

@router.get("/genres/{genre_id}" , response_model=GenreResponse)
async def get_genre(genre_id : int , db : AsyncSession = Depends(get_db)):
    return await crud.read_genre(genre_id , db)

@router.put("/genres/{genre_id}" ,response_model=GenreResponse)
async def update_genre(genre_id : int ,  genre : GenreCreate , db : AsyncSession = Depends(get_db)):
    return await crud.update_genre(genre_id , genre ,db)

@router.delete("/genres/{genre_id}")
async def delete_genre(genre_id : int , db : AsyncSession = Depends(get_db)):
    return await crud.delete_genre(genre_id , db)

