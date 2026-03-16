from fastapi import APIRouter , Depends , UploadFile , Form , Body
from database import get_db

import crud
from schemas import * 

from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(tags=["Movies"])

@router.post("/movies/" , response_model=MoviesResponse)
async def post_genre(
    name : str = Form(...),
    db : AsyncSession = Depends(get_db) , 
    image : UploadFile = None , 
    video : UploadFile = None
) :
    movie = MoviesCreate(name = name )
    return await crud.create_movie(movie , db , image , video) 

@router.get("/movies/" , response_model=list[MoviesResponse])
async def get_movies(db:AsyncSession = Depends(get_db)):
    return await crud.read_movies(db)

@router.get("/movies/{movie_id}" , response_model=MoviesResponse)
async def get_movie(movie_id : int , db : AsyncSession = Depends(get_db)):
    return await crud.read_movie(movie_id , db)

@router.put("/movies/{movie_id}" ,response_model=MoviesResponse)
async def update_movie(movie_id : int ,  movie : MoviesCreate , db : AsyncSession = Depends(get_db)):
    return await crud.update_movie(movie_id , movie ,db)

@router.delete("/movies/{movie_id}" , response_model=MoviesResponse)
async def delete_movie(movie_id : int , db : AsyncSession = Depends(get_db)):
    return await crud.delete_movie(movie_id , db)

