from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict
app = FastAPI()
class Item(BaseModel):
    id: str
    name: str
    description: str | None=None
    price: float
    tax: float | None=None

items_detail: Dict[str,Item]={}
@app.get("/")
async def read_root():
    return {"message": "Hello,  World!"}

@app.post("/items")
async def create_item(item: Item)->Dict[str, str|Item]:
    items_detail[item.id]=item
    return {"message":"item create successfully", "item": item}

@app.get("/items/{id}")
async def read_item(id: str)->Dict[str, str|Item]:
    item=items_detail.get(id)
    if(item):
        return {"message":"item found", "item":item}
    return {"message":"item not found"}

@app.put("/items")
async def update_item(item:Item)->Dict[str, str|Item]:
    store_item=items_detail.get(item.id)
    if(store_item):
        items_detail[item.id]=item
        return {"message":"item updated successfully", "item":item}
    return {"message":"item not found"}

@app.get("/items")
async def getAll_items()->Dict[str, Dict[str, Item]]:
    return {"items":items_detail}

@app.delete("/items/{id}")
async def delete_item(id: str):
    item=items_detail.get(id)
    if(item):
        del items_detail[id]
        return {"message":"item deleted successfully"}
    else :
        return {"messsage": "item not found"}
