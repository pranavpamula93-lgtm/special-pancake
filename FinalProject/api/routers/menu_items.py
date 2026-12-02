from fastapi import APIRouter, Depends, FastAPI, status, Response
from sqlalchemy.orm import Session
from ..controllers import menu_items as controller
from ..schemas import menu_items as schema
from ..dependencies.database import engine, get_db

router = APIRouter(
    tags=['Menu Items'],
    prefix="/menu_items"
)


@router.post("/", response_model=schema.MenuItems)
def create(menu_item: schema.MenuItemsCreate, db: Session = Depends(get_db)):

    return controller.create(db=db, menu_item=menu_item)


@router.get("/", response_model=list[schema.MenuItems])
def read_all(db: Session = Depends(get_db)):
    return controller.read_all(db)

@router.get("/calories/{calories}", response_model=list[schema.MenuItems])
def read_all(calories: int, db: Session = Depends(get_db)):
    matching_calories = []
    for item in controller.read_all(db=db):
        if item.calories <= calories:
            matching_calories.append(item)
    return matching_calories

@router.get("/ingredients/{ingredients}", response_model=list[schema.MenuItems])
def read_all(ingredients: str, db: Session = Depends(get_db)):
    matching_ingredients = []
    for item in controller.read_all(db=db):
        if ingredients in item.ingredients:
            matching_ingredients.append(item)
    return matching_ingredients

@router.get("/price/{price}", response_model=list[schema.MenuItems])
def read_all(price: float, db: Session = Depends(get_db)):
    matching_price = []
    for item in controller.read_all(db=db):
        if item.price <= price:
            matching_price.append(item)
    return matching_price

@router.get("/food_category/{food_category}", response_model=list[schema.MenuItems])
def read_all(food_category: str, db: Session = Depends(get_db)):
    matching_category = []
    for item in controller.read_all(db=db):
        if item.food_category == food_category:
            matching_category.append(item)
    return matching_category

@router.get("/dishes/{dishes}", response_model=list[schema.MenuItems])
def read_all(dishes: str, db: Session = Depends(get_db)):
    matching_dishes = []
    for item in controller.read_all(db=db):
        if item.dishes == dishes:
            matching_dishes.append(item)
    return matching_dishes


@router.get("/{item_id}", response_model=schema.MenuItems)
def read_one(menu_item_id: int, db: Session = Depends(get_db)):
    return controller.read_one(db, menu_item_id=menu_item_id)


@router.put("/{item_id}", response_model=schema.MenuItems)
def update(menu_item_id: int, menu_item: schema.MenuItemsUpdate, db: Session = Depends(get_db)):
    return controller.update(db=db, menu_item=menu_item, menu_item_id=menu_item_id)


@router.delete("/{item_id}")
def delete(menu_item_id: int, db: Session = Depends(get_db)):
    return controller.delete(db=db, menu_item_id=menu_item_id)