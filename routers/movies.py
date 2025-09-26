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


# the look of api 
# {
#   "page": 1,
#   "results": [
#     {
#       "adult": false,
#       "backdrop_path": "/bKxiLRPVWe2nZXCzt6JPr5HNWYm.jpg",
#       "id": 110316,
#       "name": "Alice in Borderland",
#       "original_name": "今際の国のアリス",
#       "overview": "With his two friends, a video-game-obsessed young man finds himself in a strange version of Tokyo where they must compete in dangerous games to win.",
#       "poster_path": "/Ac8ruycRXzgcsndTZFK6ouGA0FA.jpg",
#       "media_type": "tv",
#       "original_language": "ja",
#       "genre_ids": [9648, 18, 10759],
#       "popularity": 49.9102,
#       "first_air_date": "2020-12-10",
#       "vote_average": 8.2,
#       "vote_count": 2350,
#       "origin_country": [
#         "JP"
#       ]
#     },
#     {
#       "adult": false,
#       "backdrop_path": "/nAxGnGHOsfzufThz20zgmRwKur3.jpg",
#       "id": 1233413,
#       "title": "Sinners",
#       "original_title": "Sinners",
#       "overview": "Trying to leave their troubled lives behind, twin brothers return to their hometown to start again, only to discover that an even greater evil is waiting to welcome them back.",
#       "poster_path": "/4CkZl1LK6a5rXBqJB2ZP77h3N5i.jpg",
#       "media_type": "movie",
#       "original_language": "en",
#       "genre_ids": [27, 28, 53],
#       "popularity": 39.4465,
#       "release_date": "2025-04-16",
#       "video": false,
#       "vote_average": 7.5,
#       "vote_count": 2575
#     },