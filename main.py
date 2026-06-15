from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Post(BaseModel):
    title:str
    content:str

@app.get("/home")
async def home():
    return {"Message":"Hello test"}

@app.post("/create_post")
async def create_post(payload:Post):
    print("recieved payload body:",payload)
    return "valid contet"
