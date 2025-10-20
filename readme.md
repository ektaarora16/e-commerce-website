# 🛒 E-commerce Platform API

A high-performance, feature-complete backend API for a modern e-commerce application. Built with **FastAPI** and **SQLAlchemy**, this project provides a scalable foundation for handling core retail operations, user management, and secure transactions.

API endpoints: 

<img width="1902" height="927" alt="image" src="https://github.com/user-attachments/assets/83537d6b-88b3-4f4a-9681-221fcf1aa75e" />

<img width="1917" height="970" alt="image" src="https://github.com/user-attachments/assets/106277a9-1283-457a-8ee7-9e13a9881470" />

<img width="1903" height="942" alt="image" src="https://github.com/user-attachments/assets/1c7a326c-126e-4015-97c7-cf045d5f4f21" />

-----

## ✨ Key Features

| Feature Area | Description | Access Control |
| :--- | :--- | :--- |
| **User & Auth** | Secure registration, login, and profile management using **JWT Bearer Tokens** (OAuth2 flow). | Public, Authenticated |
| **Product Catalog** | Comprehensive CRUD endpoints for managing product details, stock, pricing, and category assignments. | Public, Admin |
| **Shopping Cart** | Persistent, user-specific cart functionality for adding and reviewing items before checkout. | Authenticated |
| **Order Processing** | Seamless conversion of the cart into a new order, order history retrieval, and status updates. | Authenticated, Admin |
| **Coupons & Promotions** | Dedicated management for creating and validating discount codes. | Admin Only |
| **Payments & Reviews** | Simulation of payment processing and a dedicated system for user-submitted product ratings. | Authenticated, Admin |

-----

## ⚙️ Tech Stack

This project is built on modern Python standards, emphasizing performance, stability, and maintainability.

| Layer | Technology | Role |
| :--- | :--- | :--- |
| **Web Framework** | **FastAPI** | High-speed, asynchronous API development. |
| **Database** | **PostgreSQL** | Reliable and scalable relational data storage. |
| **ORM** | **SQLAlchemy 2.0+** | Object Relational Mapping for Pythonic database interactions. |
| **Migrations** | **Alembic** | Manages database schema versioning and changes. |
| **Data Validation** | **Pydantic 2.0+** | Enforces strict type-hinting and data contracts (`schemas.py`). |
| **Security** | **JWT, Passlib (Bcrypt)** | Token-based authentication and secure password hashing. |

### Dependencies

All required packages are listed in `requirements.txt`:

```text
fastapi==0.119.0
uvicorn[standard]==0.38.0
SQLAlchemy==2.0.44
alembic==1.17.0
psycopg2-binary==2.9.11
# ... and other core libraries
```

-----

## 🚀 Getting Started

Follow these steps to set up and run the API locally.

### 1\. Environment Setup

```bash
# Clone the repository
git clone [your-repo-url]
cd ecommerce-api

# Create and activate environment
python -m venv venv
source venv/bin/activate 

# Install dependencies
pip install -r requirements.txt
```

### 2\. Configuration

Create a file named **`.env`** in the project root to store sensitive configuration.

```ini
# Database Connection (Adjust if your credentials/port are different)
DATABASE_URL=postgresql://postgres:ektaarora@localhost:5432/website

# JWT Security Settings (CRITICAL: Replace SECRET_KEY with a secure random string)
SECRET_KEY=replace_this_with_a_long_random_string 
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

### 3\. Database Initialization

Ensure your PostgreSQL instance is running. Then, run the Alembic migrations to create all the necessary tables (`users`, `products`, `orders`, etc.).

```bash
alembic upgrade head
```

### 4\. Run the Server

Start the API using Uvicorn:

```bash
uvicorn app.main:app --reload
```

The API will be live at `http://127.0.0.1:8000`.

  * **API Documentation (Swagger UI):** `http://127.0.0.1:8000/docs`
  * **Root Check:** `http://127.0.0.1:8000/` returns `{"message": "Ecommerce API"}`.

-----

## 🔐 Authentication and Authorization

Access control is managed through FastAPI dependencies defined in `app/auth_utils.py`.

### Access Levels

| Access Level | Dependency Check | Example Route |
| :--- | :--- | :--- |
| **Public** | None | `GET /products/` |
| **Authenticated** | `get_current_user` | `POST /orders/` (Create Order) |
| **Admin Only** | `get_current_admin` | `POST /coupons/` (Create Coupon) |

### Login Flow

1.  Send user credentials to `POST /login`.
2.  Receive a `token` (JWT) in the response.
3.  For all subsequent protected requests, include the token in the header:
    `Authorization: Bearer <your-access-token>`

-----

## 🏗️ Architecture and Data Model

The project utilizes a modular structure for clear separation of concerns:

### Project Structure

```
ecommerce-api/
├── app/
│   ├── routers/       # API endpoints grouped by feature (cart, orders, products, etc.)
│   ├── auth_utils.py  # Security logic (token handling, user verification)
│   ├── crud.py        # Isolated layer for all database interactions
│   ├── models.py      # Database table definitions (SQLAlchemy)
│   └── schemas.py     # Data validation and serialization (Pydantic)
├── .env               # Environment configuration
└── requirements.txt   # Project dependencies
```

### Database Schema Diagram

The database is built around standard e-commerce relationships, with cascaded deletes and explicit foreign keys to maintain data integrity.

| Model | Key Relationships |
| :--- | :--- |
| **User** | $1 \to N$ **Orders**, $1 \to N$ **Reviews**, $1 \to 1$ **Cart** |
| **Product** | $1 \to N$ **Reviews**, $1 \to N$ **OrderItems**, $N \to 1$ **Category** |
| **Order** | $1 \to N$ **OrderItems**, $1 \to 1$ **Payment** |

-----

## 🌐 API Endpoint Reference

A quick reference for the major functionalities implemented:

| Module | Method | Endpoint | Description | Access |
| :--- | :--- | :--- | :--- | :--- |
| **auth** | `POST` | `/login` | Authenticate and get JWT. | Public |
| **users** | `POST` | `/users/` | Register a new account. | Public |
| **products** | `GET` | `/products/` | List all products. | Public |
| **products** | `POST` | `/products/` | Add a new product to the catalog. | Admin |
| **cart** | `POST` | `/cart/items/` | Add an item to the authenticated user's cart. | User |
| **orders** | `POST` | `/orders/` | Checkout: create a new order from the cart. | User |
| **orders** | `GET` | `/orders/` | View current user's order history. | User |
| **orders** | `GET` | `/orders/all` | View all system orders. | Admin |
| **coupons** | `POST` | `/coupons/` | Create a new discount coupon. | Admin |
| **reviews** | `POST` | `/reviews/` | Submit a review/rating for a product. | User |






