from fastapi import FastAPI
from app.api import videos

app = FastAPI()

app.include_router(videos.router)
