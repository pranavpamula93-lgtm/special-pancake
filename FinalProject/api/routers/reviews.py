from fastapi import APIRouter, Depends, FastAPI, status, Response
from sqlalchemy.orm import Session
from ..dependencies.database import engine, get_db
from ..controllers import reviews
from ..schemas import reviews as schemas

router = APIRouter(
    tags=['Reviews'],
    prefix="/reviews",
    responses={404: {"description": "Not found"}},
)

# API endpoints for reviews
@router.post("/", response_model= schemas.Reviews, tags=["Reviews"])
def create_review(review: schemas.Reviews, db: Session = Depends(get_db)):
    return reviews.create_review(db=db, request=review)