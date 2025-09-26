from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.requests import Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from routers import movies, users, auth
from config import settings
import uvicorn
import os
import time
import requests
import dotenv

dotenv.load_dotenv()

Access_Token = os.getenv("Access_Token")
Api_key = os.getenv("Api_key")

app = FastAPI(title="Movies api with FastAPI", version="0.1.0")
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def home():
    with open("templates/index.html", "r") as file:
        content = file.read()   
    return HTMLResponse(content=content, status_code=200)

@app.get("/health")
async def health_check():
    return {"status": "ok" , "message": "Service is healthy" ,"timestamp": time.time()}

@app.get("/api")
async def api():
    url = "https://api.themoviedb.org/3/trending/all/day?language=en-US"
    headers = {
        "accept" : "application/json",
        "Authorization" : f"Bearer {Access_Token}"
    }
    response = requests.get(url, headers=headers)
    data = response.json()
    return data

app.include_router(movies.router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# app.include_router(movies.router)
# app.include_router(users.router)
# app.include_router(auth.router)

if __name__ == "__main__":  
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)