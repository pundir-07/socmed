import math
from pydantic import Field
import random
from typing import Optional
from fastapi import FastAPI,Path
from pydantic import BaseModel

app = FastAPI()

class Book(BaseModel):
    id:Optional[str]=None
    title:str= Field(min_length=6)
    author:str
    description:str=Field(min_length=20)
    rating:int

    model_config={
        "json_schema_extra":{
            "example":{
                "id":'1234',
                "title":"What a title",
                "author":"Author ji",
                "description":"Solution to delusion",
                "rating":5
            }
        }
    }

books=[]
@app.get("/")
async def home():
    return {"message":"Hello test"}

@app.post("/books")
async def create_post(payload:Book):
    try:
        print("recieved payload body:",payload)
        id = math.floor( random.random()*1000)
        book= payload.dict()
        book["id"]=id
        books.append(book)
        return books
    except Exception as error:
        print('Error: ',error)

@app.get("/books/{id}")
def get_posts(id:int=Path(gt=0)):
    print(f"User requesting for post with id : {id}, {type(id)}")
    # return posts
    for post in books:
        if post.get("id")== id:
            return books

@app.get("/books")
def get_posts(title:str):
    print(f"User requesting for post with title : {title}, {type(title)}")
    # return posts
    for post in books:
        if post.get("title")== title:
            return books
            