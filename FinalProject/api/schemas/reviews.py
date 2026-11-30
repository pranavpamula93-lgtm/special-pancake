from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class ReviewsBase(BaseModel):
    rating: float
    review: str
    customer_id: int

class ReviewsCreate(ReviewsBase):
    pass

class ReviewsUpdate(BaseModel):
    resource_amount: Optional[int] = None

class Reviews(ReviewsBase):
    id: int

    class ConfigDict:
        from_attributes = True
