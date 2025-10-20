from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from typing import List
from datetime import datetime

from app import schemas, models
from app.auth_utils import get_current_admin

router = APIRouter(
    prefix="/coupons",
    tags=["coupons"]
)

# Create a new coupon
@router.post("/", response_model=schemas.Coupon)
def create_coupon(coupon: schemas.CouponCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_admin)):
    existing_coupon = db.query(models.Coupon).filter(models.Coupon.code == coupon.code).first()
    if existing_coupon:
        raise HTTPException(status_code=400, detail="Coupon code already exists")
    
    new_coupon = models.Coupon(
        code=coupon.code,
        description=coupon.description,
        discount_percent=coupon.discount_percent,
        is_active=coupon.is_active if hasattr(coupon, "is_active") else True,
        expires_at=coupon.expires_at
    )
    db.add(new_coupon)
    db.commit()
    db.refresh(new_coupon)
    return new_coupon

# Get all coupons
@router.get("/", response_model=List[schemas.Coupon])
def get_coupons(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    coupons = db.query(models.Coupon).offset(skip).limit(limit).all()
    return coupons

# Get coupon by ID
@router.get("/{coupon_id}", response_model=schemas.Coupon)
def get_coupon(coupon_id: int, db: Session = Depends(get_db)):
    coupon = db.query(models.Coupon).filter(models.Coupon.id == coupon_id).first()
    if not coupon:
        raise HTTPException(status_code=404, detail="Coupon not found")
    return coupon

# Optional: deactivate coupon
@router.patch("/{coupon_id}/deactivate", response_model=schemas.Coupon)
def deactivate_coupon(coupon_id: int, db: Session = Depends(get_db)):
    coupon = db.query(models.Coupon).filter(models.Coupon.id == coupon_id).first()
    if not coupon:
        raise HTTPException(status_code=404, detail="Coupon not found")
    coupon.is_active = False
    db.commit()
    db.refresh(coupon)
    return coupon
