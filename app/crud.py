# app/crud.py
from sqlalchemy.orm import Session
from . import models, schemas
from passlib.context import CryptContext
from sqlalchemy import select, delete

# Users
def get_user_by_email(db: Session, email: str):
    return db.execute(select(models.User).where(models.User.email == email)).scalars().first()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Safe password hashing (truncate to 72 bytes)
def hash_password(password: str) -> str:
    return pwd_context.hash(password.encode("utf-8")[:72])

def create_user(db: Session, user: schemas.UserCreate):
    hashed = hash_password(user.password)
    db_user = models.User(
        name=user.name,
        email=user.email,
        password_hash=hashed,
        is_admin=False
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user(db: Session, user_id: int):
    return db.execute(select(models.User).where(models.User.id == user_id)).scalars().first()

def update_user(db: Session, user: models.User, user_update: schemas.UserUpdate):
    for field, value in user_update.model_dump(exclude_unset=True).items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    return user



# Categories
def create_category(db: Session, category: schemas.CategoryBase):
    db_cat = models.Category(name=category.name, description=category.description)
    db.add(db_cat)
    db.commit()
    db.refresh(db_cat)
    return db_cat

def list_categories(db: Session, skip: int = 0, limit: int = 100):
    return db.execute(select(models.Category).offset(skip).limit(limit)).scalars().all()

# Products
def create_product(db: Session, product: schemas.ProductBase):
    if product.category_id == 0:
        product.category_id = None
    db_prod = models.Product(**product.model_dump())
    db.add(db_prod)
    db.commit()
    db.refresh(db_prod)
    return db_prod

def get_product(db: Session, product_id: int):
    return db.get(models.Product, product_id)

def list_products(db: Session, skip: int = 0, limit: int = 100):
    return db.execute(select(models.Product).offset(skip).limit(limit)).scalars().all()

def update_product(db: Session, product_id: int, product_update: schemas.ProductUpdate):
    db_product = get_product(db, product_id)
    if not db_product:
        return None
    for field, value in product_update.model_dump(exclude_unset=True).items():
        setattr(db_product, field, value)
    db.commit()
    db.refresh(db_product)
    return db_product

def delete_product(db: Session, product_id: int):
    db_product = get_product(db, product_id)
    if not db_product:
        return None
    db.delete(db_product)
    db.commit()
    return db_product

# Cart (create-on-demand)
def get_or_create_cart(db: Session, user_id: int):
    cart = db.execute(select(models.Cart).where(models.Cart.user_id == user_id)).scalars().first()
    if not cart:
        cart = models.Cart(user_id=user_id)
        db.add(cart)
        db.commit()
        db.refresh(cart)
    return cart

def add_cart_item(db: Session, cart_id: int, product_id: int, qty: int):
    item = models.CartItem(cart_id=cart_id, product_id=product_id, quantity=qty)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

# Orders
def create_order_from_cart(db: Session, user_id: int, shipping_address: str):
    cart = db.execute(select(models.Cart).where(models.Cart.user_id == user_id)).scalars().first()
    if not cart or not cart.items:
        raise ValueError("Cart empty")
    total = 0
    order = models.Order(user_id=user_id, shipping_address=shipping_address, status="pending")
    db.add(order)
    db.flush()
    for ci in cart.items:
        unit_price = float(ci.product.price)
        subtotal = unit_price * ci.quantity
        total += subtotal
        oi = models.OrderItem(order_id=order.id, product_id=ci.product_id, quantity=ci.quantity, unit_price=unit_price, subtotal=subtotal)
        db.add(oi)
    order.total_amount = total
    # empty cart
    db.execute(delete(models.CartItem).where(models.CartItem.cart_id == cart.id))
    db.commit()
    db.refresh(order)
    return order

def list_all_orders(db: Session, skip: int = 0, limit: int = 100):
    return db.execute(select(models.Order).offset(skip).limit(limit)).scalars().all()

def update_order_status(db: Session, order_id: int, status: str):
    db_order = db.get(models.Order, order_id)
    if not db_order:
        return None
    db_order.status = status
    db.commit()
    db.refresh(db_order)
    return db_order

def list_payments(db: Session, skip: int = 0, limit: int = 100):
    return db.execute(select(models.Payment).offset(skip).limit(limit)).scalars().all()
