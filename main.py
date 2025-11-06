from fastapi import FastAPI, Depends
import models
from database import engine, get_db
from schemas import Item
from typing import Dict, List
from sqlalchemy.orm import Session
app=FastAPI()

models.Base.metadata.create_all(bind=engine)

#home pge
@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI application!"}
# create item
@app.post("/item", response_model=Dict[str,str|Item])
async def create_item(item:Item, db:Session=Depends(get_db)):
    item_model=models.ItemModel(
        name=item.name,
        description=item.description,
        price=item.price,
        tax=item.tax
    )
    db.add(item_model)
    db.commit()
    db.refresh(item_model)
    return {"message": "item created successful", "item": item_model}

# get item by id
@app.get("/item/{item_id}", response_model=Dict[str,str|Item])
async def read_item(item_id: int, db: Session=Depends(get_db)):
    item_model=db.query(models.ItemModel).filter(models.ItemModel.id==item_id).first()
    if(item_model):
        return {"message": "item exist successful", "item": item_model}
    else: return{"message": "item not exist"}

# get all items
@app.get("/item", response_model=Dict[str, str|List[Item]])
async def read_AllItem(db: Session=Depends(get_db)):
    all_items=db.query(models.ItemModel).all()
    return {"message": "all items retrieved successful", "items":all_items}

#update item
@app.put("/item/{item_id}", response_model=Dict[str,str|Item])
async def update_item(item_id:int, item:Item, db:Session=Depends(get_db)):
    item_model=db.query(models.ItemModel).filter(models.ItemModel.id==item_id).first()
    if(item_model):
        item_model.name=item.name
        item_model.description=item.description
        item_model.price=item.price 
        db.commit()
        db.refresh(item_model)
        return {"message": "item updated successful", "item": item_model}
    else: return{"message": "item not exist"}

# delete item
@app.delete("/item/{item_id}", response_model=Dict[str,str])
async def delete_item(item_id:int, db:Session=Depends(get_db)):
    delete_item=db.query(models.ItemModel).filter(models.ItemModel.id==item_id).first()
    if(delete_item):
        db.delete(delete_item)
        db.commit()
        return {"message": "item deleted successful"}
    else: return{"message": "item not exist"}