"""FastAPI routes ONLY: parse input, call services, translate exceptions.
Use plain `def` endpoints (no async). Path IDs must be positive integers.

Run:   python -m uvicorn main:app --reload
Docs:  http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI, HTTPException, Path, Query  # noqa: F401

import data
import services  # noqa: F401
from exceptions import BusinessRuleError, ConflictError, NotFoundError
from schemas import (  # noqa: F401
    CartItemRequest, CartRemoveRequest, CouponRequest,
    CustomerCreate, OrderCreate, StatusUpdate,
)

app = FastAPI(title="Food Delivery System")

data.load_seed_data()   # once at startup


# ---- Exception translation (one place) ----
# TODO: either use @app.exception_handler(NotFoundError) etc. returning
# JSONResponse({"detail": str(exc)}, status_code=...), or wrap each route.
# Mapping: NotFoundError->404, BusinessRuleError->400, ConflictError->409.
# Avoid bare `except:` blocks.


@app.get("/home")
def home():
    return {"message": "Welcome to Food Delivery System"}


# ---- Customers ----
# POST /customers                          -> 201
# GET  /customers/{customer_id}
# GET  /customers/{customer_id}/orders

# ---- Restaurants ----
# GET  /restaurants?cuisine=&is_open=
# GET  /restaurants/{restaurant_id}/menu?food_type=&is_available=

# ---- Cart ----
# GET  /cart/{customer_id}
# POST /cart/{customer_id}/add             body: item_id, quantity
# POST /cart/{customer_id}/update          body: item_id, quantity
# POST /cart/{customer_id}/remove          body: item_id
# POST /cart/{customer_id}/clear           no body
# POST /cart/{customer_id}/coupon          body: coupon_code
# GET  /cart/{customer_id}/bill

# ---- Orders ----
# POST /orders                             -> 201
# GET  /orders/{order_id}
# POST /orders/{order_id}/status           body: status
# POST /orders/{order_id}/cancel           no body

# ---- Reports ----
# GET  /reports/summary
# (optional) GET /reports/log              -> read orders.log
#
# NOTE: declare fixed paths like /reports/summary before any /{param} routes
# that could shadow them.
