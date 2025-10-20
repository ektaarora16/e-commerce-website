# app/main.py
from fastapi import FastAPI
from .database import engine, Base
from .routers import users, products, cart, orders, payments, reviews , categories, coupons , auth , admin
import os

app = FastAPI(title="Ecommerce API")

# create tables (in dev); in production use alembic migrations
Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(auth.router)
app.include_router(admin.router)
app.include_router(categories.router)
app.include_router(products.router)
app.include_router(cart.router)
app.include_router(orders.router)
app.include_router(coupons.router)
app.include_router(payments.router)
app.include_router(reviews.router)


@app.get("/")
def read_root():
    return {"message": "Ecommerce API"}
