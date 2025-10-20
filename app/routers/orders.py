# app/routers/orders.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import crud, schemas, models
from ..auth_utils import get_current_user, get_current_admin

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/", response_model=schemas.OrderOut)
def create_order(
    order: schemas.OrderCreate, 
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(get_current_user)
):
    new_order = crud.create_order_from_cart(db, current_user.id, order.shipping_address)
    return new_order

@router.get("/", response_model=list[schemas.OrderOut])
def read_orders(
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(get_current_user)
):
    orders = db.query(models.Order).filter(models.Order.user_id == current_user.id).all()
    return orders

@router.get("/all", response_model=list[schemas.OrderOut])
def list_all_orders(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(get_current_admin)
):
    orders = crud.list_all_orders(db, skip=skip, limit=limit)
    return orders

@router.put("/{order_id}", response_model=schemas.OrderOut)
def update_order_status(
    order_id: int, 
    order_update: schemas.OrderUpdate, 
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(get_current_admin)
):
    updated_order = crud.update_order_status(db, order_id, order_update.status)
    if updated_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return updated_order