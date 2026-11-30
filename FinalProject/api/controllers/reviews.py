from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response, Depends
from ..models import reviews as models
from sqlalchemy.exc import SQLAlchemyError

# Create a new instance of the reviews model with the given data
def create_review(db: Session, request):
    db_review = models.Reviews(
        rating = request.rating,
        review = request.review
    )

    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review
