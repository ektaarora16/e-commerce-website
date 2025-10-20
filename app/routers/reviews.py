# app/routers/reviews.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, models
from ..database import get_db
from ..auth_utils import get_current_user

router = APIRouter(prefix="/reviews", tags=["reviews"])

@router.post("/", response_model=schemas.ReviewOut)
def add_review(
    review: schemas.ReviewCreate, 
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(get_current_user)
):
    product = db.get(models.Product, review.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db_review = models.Review(
        user_id=current_user.id, 
        product_id=review.product_id, 
        rating=review.rating, 
        comment=review.comment
    )
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review