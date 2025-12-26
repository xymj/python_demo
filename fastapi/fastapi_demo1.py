import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Union

app = FastAPI()

class Item(BaseModel):
    name: str
    description: Union[str,None] = None
    price: float
    phone: Union[int, None] = None

@app.get("/")
async def greet():
    return "Hello"

@app.get("/index")
async def index():
   return {"message": "Hello World"}

@app.post("/items/{item_id}")
async def read_item(item: Item, item_id: int):
    return {"item_id": item_id, "item": item}

@app.post("/create/items")
async def create_item(item: Item):
    item_dict = item.dict()
    if item.phone:
        price_with_tax = item.price + item.phone
        item_dict.update({"price_with_tax": price_with_tax})
    return item_dict

#  uvicorn fastapi_demo1:app --reload  不定义main，此命令直接启动
if __name__ == "__main__":
    uvicorn.run("fastapi_demo1:app", host="0.0.0.0", port=8000, reload=True)