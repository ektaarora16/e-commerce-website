# app/routers/auth.py
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm 
from sqlalchemy.orm import Session
from datetime import timedelta

from app import schemas, models
from app.database import get_db
from app.auth_utils import verify_password, create_access_token, generate_client_secret, get_current_user

router = APIRouter(
    tags=["auth"]
)

@router.post("/login", response_model=schemas.Token)
# 👈 MODIFICATION: Use OAuth2PasswordRequestForm
def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # The 'username' field from the form is mapped to 'email' in your current setup
    user = db.query(models.User).filter(models.User.email == user_credentials.username).first() 
    
    # Use user_credentials.password for the password
    if not user or not verify_password(user_credentials.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    access_token_expires = timedelta(minutes=60)
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )
    client_secret = generate_client_secret()

    # You can store the client_secret in DB if needed for API auth
    # Example: user.client_secret = client_secret

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "client_secret": client_secret
    }

@router.get("/users/me", response_model=schemas.UserOut)
def read_users_me(current_user: models.User = Depends(get_current_user)):
    return current_user