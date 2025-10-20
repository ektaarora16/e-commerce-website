# app/routers/admin.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas
from app.auth_utils import get_current_admin

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)

@router.post("/", response_model=schemas.AdminOut)
def create_admin(admin: schemas.AdminCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_admin)):
    existing_admin = db.query(models.Admin).filter(models.Admin.user_id == admin.user_id).first()
    if existing_admin:
        raise HTTPException(status_code=400, detail="User is already an admin")

    new_admin = models.Admin(user_id=admin.user_id, role=admin.role)
    db.add(new_admin)

    # Also set is_admin flag in users table
    user = db.query(models.User).filter(models.User.id == admin.user_id).first()
    if user:
        user.is_admin = True

    db.commit()
    db.refresh(new_admin)
    return new_admin


@router.get("/", response_model=list[schemas.AdminOut])
def list_admins(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_admin)):
    admins = db.query(models.Admin).all()
    return admins