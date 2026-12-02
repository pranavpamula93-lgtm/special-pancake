import datetime

from fastapi import APIRouter, Depends, FastAPI, status, Response
from sqlalchemy.orm import Session
from ..controllers import orders, menu_items, payments
from ..schemas import orders as schema
from ..dependencies.database import engine, get_db

router = APIRouter(
    tags=['Orders'],
    prefix="/orders"
)


@router.post("/", response_model=schema.Order)
def create(request: schema.OrderCreate, db: Session = Depends(get_db)):
    return orders.create(db=db, request=request)


@router.get("/", response_model=list[schema.Order])
def read_all(db: Session = Depends(get_db)):
    return orders.read_all(db)

@router.get("/tracking_number/{tracking_number}", response_model=list[schema.Order])
def read_tracking_numbers(tracking_number: int, db: Session = Depends(get_db)):
    matching_number = []
    for item in orders.read_all(db=db):
        if item.tracking_number == tracking_number:
            matching_number.append(item)
    return matching_number

@router.get("/order_date/{order_date}", response_model=list[schema.Order])
def read_dates(date1: datetime.datetime, date2: datetime.datetime, db: Session = Depends(get_db)):
    matching_date = []
    for item in orders.read_all(db=db):
        if item.order_date >= date1 and item.order_date <= date2:
            matching_date.append(item)
    return matching_date

@router.get("/total_price/{total_price}")
def revenue_within_date_interval(date1: datetime.datetime, date2: datetime.datetime, db: Session = Depends(get_db)):
    revenue = 0
    for item in orders.read_all(db=db):
        if item.order_date >= date1 and item.order_date <= date2:
            revenue += item.total_price
    return revenue

@router.get("/{item_id}", response_model=schema.Order)
def read_one(item_id: int, db: Session = Depends(get_db)):
    return orders.read_one(db, item_id=item_id)


@router.put("/{item_id}", response_model=schema.Order)
def update(item_id: int, request: schema.OrderUpdate, db: Session = Depends(get_db)):
    return orders.update(db=db, request=request, item_id=item_id)


@router.delete("/{item_id}")
def delete(item_id: int, db: Session = Depends(get_db)):
    return orders.delete(db=db, item_id=item_id)
