from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from database import Base , engine , MEDIA_DIR
import uvicorn

from routers.genre import router as genre_router
from routers.movie import router as movie_router 


async def init():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app = FastAPI()
app.mount(f"/{MEDIA_DIR}" , StaticFiles(directory=MEDIA_DIR) , name= 'media')


@app.on_event('startup')
async def start():
    await init()

app.include_router(genre_router)
app.include_router(movie_router)

if __name__ == "__main__":
    uvicorn.run(app)

