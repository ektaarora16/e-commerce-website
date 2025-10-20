# app/routers/payments.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas, crud
from ..auth_utils import get_current_admin
from typing import List

router = APIRouter(prefix="/payments", tags=["payments"])

@router.post("/", response_model=dict)
def create_payment(payment: schemas.PaymentCreate, db: Session = Depends(get_db)):
    order = db.get(models.Order, payment.order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    pay = models.Payment(order_id=payment.order_id, payment_method=payment.payment_method, amount=payment.amount, status="completed")
    db.add(pay)
    order.status = "paid"
    db.commit()
    db.refresh(pay)
    return {"payment_id": pay.id, "status": pay.status}

@router.get("/", response_model=List[schemas.PaymentOut])
def list_payments(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(get_current_admin)
):
    payments = crud.list_payments(db, skip=skip, limit=limit)
    return payments
