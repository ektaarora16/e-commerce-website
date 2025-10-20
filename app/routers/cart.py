# app/routers/cart.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import crud, schemas, models
from ..auth_utils import get_current_user

router = APIRouter(prefix="/cart", tags=["cart"])

@router.post("/items/", response_model=schemas.CartItemOut)
def add_item_to_cart(
    item: schemas.CartItemCreate, 
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(get_current_user)
):
    cart = crud.get_or_create_cart(db, current_user.id)
    cart_item = crud.add_cart_item(db, cart.id, item.product_id, item.quantity)
    return cart_item

@router.get("/", response_model=schemas.CartOut)
def read_cart(
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(get_current_user)
):
    cart = crud.get_or_create_cart(db, current_user.id)
    return cart