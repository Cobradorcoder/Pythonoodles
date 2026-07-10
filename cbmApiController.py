#cbmAPI\Scripts\activate.bat
from fastapi import FastAPI

cbmApi = FastAPI()

@cbmApi.get("/")
async def root():
    return {"message": "Hello World"}


