from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException , UploadFile

from pathlib import Path
import shutil

from models import * 
from schemas import * 

from sqlalchemy import select
from database import MEDIA_DIR

async def create_genre(genre : GenreCreate , db : AsyncSession) -> GenreResponse :
    db_genre = Genre(**genre.model_dump())
    db.add(db_genre)
    await db.commit()
    await db.refresh(db_genre)

    return GenreResponse.model_validate(db_genre)

async def read_genres(db:AsyncSession) -> list[GenreResponse]:
    stmt = await db.execute(select(Genre))
    genre = stmt.scalars().all()

    return [GenreResponse.model_validate(g) for g in genre]

async def read_genre(genre_id : int , db : AsyncSession) -> GenreResponse:
    db_genres = await db.get(Genre , genre_id)

    if db_genres is None:
        raise HTTPException(404 , "Genre Not Found")
    
    return GenreResponse.model_validate(db_genres)
    
async def update_genre(genre_id : int , genre : GenreCreate , db : AsyncSession) -> GenreResponse:
    db_genre = await  db.get(Genre , genre_id)

    if db_genre is None:
        raise HTTPException(404 , "Genre Not Found")
    
    for attr, value in genre.model_dump().items():
        setattr(db_genre , attr , value)

    
    await db.commit()
    await db.refresh(db_genre)
    return GenreResponse.model_validate(db_genre)
    
async def delete_genre(genre_id : int , db : AsyncSession) -> dict:
    db_genre = await db.get(Genre , genre_id)

    if db_genre is None:
        raise HTTPException(404 , "Genre Not Found")
    
    await db.delete(db_genre)
    await db.commit()

    return {"message" : "Genre Has Been Deleted Successfully"}

async def create_movie(movie:MoviesCreate , db : AsyncSession , image:UploadFile = None , video:UploadFile = None) -> MoviesResponse :

    if image : 
        image_extension = image.filename.lower().split(".")[-1] 
        if image_extension  not in ["jpg" , "png"]:
            raise HTTPException(400 , 'The image type can only be either jpg or png')
        

    if video : 
        video_extension = video.filename.lower().split(".")[-1] 
        if video_extension  not in ["mp4" , "avi"]:
            raise HTTPException(400 , 'The video type can only be either mp4 or avi')


    
    db_movie = Movies(**movie.model_dump())

    db.add(db_movie)
    await db.commit()
    await db.refresh(db_movie)

    if image:
        image_path = Path(MEDIA_DIR) / f"movies_{db_movie.id}_image.{image_extension}"
        with image_path.open("wb") as buffer:
            shutil.copyfileobj(image.file , buffer)
        db_movie.image = str(image_path)

    if video:
        video_path = Path(MEDIA_DIR) / f"movies_{db_movie.id}_video.{video_extension}"
        with video_path.open("wb") as buffer:
            shutil.copyfileobj(video.file , buffer)
        db_movie.video = str(video_path)

    await db.commit()
    await db.refresh(db_movie)


    return MoviesResponse.model_validate(db_movie)

async def read_movies(db:AsyncSession) -> list[MoviesResponse] :
    stmt = await db.execute(select(Movies))
    movies = stmt.scalars().all()

    return [MoviesResponse.model_validate(movie) for movie in movies]

async def read_movie(movie_id : int , db : AsyncSession) -> MoviesResponse:
    db_movie = await db.get(Movies , movie_id)

    if db_movie is None:
        raise HTTPException(404 , "Movie Not Found")
    
    return MoviesResponse.model_validate(db_movie) 
    
async def update_movie(movie_id : int , movie : MoviesCreate , db : AsyncSession) -> MoviesResponse:
    db_movie = await db.get(Movies , movie_id)

    if db_movie is None:
        raise HTTPException(404 , "Movie Not Found")
    
    for attr, value in movie.model_dump().items():
        setattr(db_movie , attr , value)

    
    await db.commit()
    return MoviesResponse.model_validate(db_movie) 
    
async def delete_movie(movie_id : int , db : AsyncSession) -> dict:
    db_movie = db.get(Movies , movie_id)

    if db_movie is None:
        raise HTTPException(404 , "Movie Not Found")
    
    await db.delete(db_movie)
    await db.commit()

    return {"message" : "Movie Has Been Deleted Successfully"}
