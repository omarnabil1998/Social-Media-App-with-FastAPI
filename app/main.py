from multiprocessing import synchronize
from random import randrange
from typing import Optional, List
from fastapi import FastAPI, Response, status, HTTPException, Depends
from fastapi.params import Body
from pydantic import BaseModel
from sqlalchemy.orm import Session
import psycopg2
from psycopg2.extras import RealDictCursor # because by default we won't get the columns names when we execute sql commands
import time
from . import models, schemas, utils
from .database import engine, get_db
from .routers import user, post, auth

models.Base.metadata.create_all(bind=engine)
app = FastAPI()

while True:
    try:
        conn = psycopg2.connect(host = 'localhost', database = 'fastapi', user = 'postgres', 
                                password = '123456', cursor_factory = RealDictCursor )
        cursor = conn.cursor()
        print("Connection to DB was successful")
        break

    except Exception as error:
        print("Connection to DB Failed")
        print("Error: ", error)
        time.sleep(2)

my_posts = [{"title": "title of post 1", "content": "content of post 1", "id": 1}, 
            {"title": "title of post 2", "content": "content of post 2", "id": 2}]

def find_post(id):
    for p in my_posts:
        if p["id"] == id:
            return p

def get_post_index(id):
    for index,p in enumerate(my_posts):
        if p["id"] == id:
            return index

app.include_router(user.router)
app.include_router(post.router)
app.include_router(auth.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}
