from fastapi import APIRouter , HTTPException
from typing import List
import requests
import dotenv
import os 

dotenv.load_dotenv()

Access_Token = os.getenv("Access_Token")
Api_key = os.getenv("Api_key")

router = APIRouter(
    prefix="/movies",
    tags=["Movies"]
)

@router.get("/trending")
async def get_trending():
    url = "https://api.themoviedb.org/3/trending/all/day?language=en-US"
    headers = {
        "accept" : "application/json",
        "Authorization" : f"Bearer {Access_Token}"
    }

    response = requests.get(url, headers=headers)
    data = response.json()
    return data
@router.get("/popular")
async def get_popular():
    url = "https://api.themoviedb.org/3/movie/popular?language=en-US"
    headers = {
        "accept" : "application/json",
        "Authorization" : f"Bearer {Access_Token}"
    }

    response = requests.get(url, headers=headers)
    data = response.json()
    return data

@router.get("/person")
async def get_person():
    url = "https://api.themoviedb.org/3/trending/person/day?language=en-US"
    headers = {
        "accept" : "application/json",
        "Authorization" : f"Bearer {Access_Token}"
    }

    response = requests.get(url, headers=headers)
    data = response.json()
    return data

@router.get("/translations")
async def get_translations():
    url = "https://api.themoviedb.org/3/tv/series_id/season/season_number/translations"
    headers = {
        "accept" : "application/json",
        "Authorization" : f"Bearer {Access_Token}"
    }

    response = requests.get(url, headers=headers)
    data = response.json()
    return data

