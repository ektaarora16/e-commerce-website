# app/schemas.py
from pydantic import BaseModel, EmailStr, constr
from typing import Optional, List
from datetime import datetime

# ----- User Schemas -----
class UserBase(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    address: Optional[str] = None

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None

class UserOut(UserBase):
    id: int
    is_admin: bool
    created_at: datetime

    model_config = {
        "from_attributes": True
    }


# ------------------ Categories ------------------ #
from pydantic import BaseModel

class CategoryBase(BaseModel):
    name: str

class CategoryCreate(CategoryBase):
    pass

class Category(CategoryBase):
    id: int

    model_config = {
        "from_attributes": True
    }


# ------------------ Products ------------------ #
class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    stock_qty: int
    category_id: Optional[int]
    brand: Optional[str]

class ProductOut(ProductBase):
    id: int
    created_at: datetime

    model_config = {
        "from_attributes": True
    }

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    stock_qty: Optional[int] = None
    category_id: Optional[int] = None
    brand: Optional[str] = None

# ------------------ Cart ------------------ #
class CartItemOut(BaseModel):
    id: int
    product_id: int
    quantity: int

    model_config = {
        "from_attributes": True
    }

class CartItemCreate(BaseModel):
    product_id: int
    quantity: int

class CartOut(BaseModel):
    id: int
    user_id: int
    items: List[CartItemOut] = []

    model_config = {
        "from_attributes": True
    }

# ------------------ Orders ------------------ #
class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int

class OrderItemOut(BaseModel):
    id: int
    product_id: int
    quantity: int
    unit_price: float
    subtotal: float

    model_config = {
        "from_attributes": True
    }

class OrderCreate(BaseModel):
    items: List[OrderItemCreate]
    shipping_address: str
    coupon_code: Optional[str] = None

class OrderOut(BaseModel):
    id: int
    user_id: int
    order_date: datetime
    status: str
    total_amount: float
    items: List[OrderItemOut] = []

    model_config = {
        "from_attributes": True
    }

class OrderUpdate(BaseModel):
    status: str




# ------------------ Coupons ------------------ #
class CouponBase(BaseModel):
    code: str
    description: Optional[str] = None
    discount_percent: float
    is_active: Optional[bool] = True
    expires_at: Optional[datetime] = None

class CouponCreate(CouponBase):
    pass

class Coupon(CouponBase):
    id: int

    model_config = {
        "from_attributes": True
    }

# ------------------ Payments ------------------ #
class PaymentCreate(BaseModel):
    order_id: int
    payment_method: str
    amount: float

class PaymentOut(BaseModel):
    id: int
    order_id: int
    payment_method: str
    amount: float
    status: str
    transaction_id: Optional[str] = None
    created_at: datetime

    model_config = {
        "from_attributes": True
    }

# ------------------ Reviews ------------------ #
class ReviewCreate(BaseModel):
    product_id: int
    rating: int
    comment: Optional[str] = None

class ReviewOut(BaseModel):
    id: int
    product_id: int
    user_id: int
    rating: int
    comment: Optional[str] = None
    created_at: datetime

    model_config = {
        "from_attributes": True
    }

# ------------------ Auth ------------------ #
from pydantic import BaseModel

class Token(BaseModel):
    access_token: str
    token_type: str
    client_secret: str

class Login(BaseModel):
    email: str
    password: str



class AdminCreate(BaseModel):
    user_id: int
    role: Optional[str] = "superadmin"

class AdminOut(BaseModel):
    id: int
    user_id: int
    role: Optional[str]
    created_at: datetime

    model_config = {
        "from_attributes": True
    }
