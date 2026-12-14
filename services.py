"""Business operations. No FastAPI imports here - raise custom exceptions and
let main.py translate them. Each function should VALIDATE FIRST, MUTATE LAST so
a failed request leaves data unchanged."""

# ---------- Customers ----------

def register_customer(customer_id, name, mobile, address):
    """TODO: validate name (>=3 chars trimmed), mobile, address not blank.
    Reject duplicate ID or mobile (ConflictError)."""
    raise NotImplementedError


def get_customer(customer_id):
    """TODO: NotFoundError if missing."""
    raise NotImplementedError


# ---------- Restaurants and menu ----------

def list_restaurants(cuisine=None, is_open=None):
    """TODO: optional filters (case-insensitive cuisine). Empty list is valid."""
    raise NotImplementedError


def get_menu(restaurant_id, food_type=None, is_available=None):
    """TODO: NotFoundError for unknown restaurant; optional filters."""
    raise NotImplementedError


# ---------- Cart ----------

def get_cart(customer_id):
    """TODO: customer must exist; create an empty cart on first use."""
    raise NotImplementedError


def add_to_cart(customer_id, item_id, quantity):
    """TODO: validate customer, item, restaurant open, item available."""
    raise NotImplementedError


def update_cart_item(customer_id, item_id, quantity):
    raise NotImplementedError


def remove_cart_item(customer_id, item_id):
    raise NotImplementedError


def clear_cart(customer_id):
    raise NotImplementedError


def apply_coupon(customer_id, coupon_code):
    """TODO: unknown/ineligible -> BusinessRuleError; new valid coupon replaces old."""
    raise NotImplementedError


def get_bill(customer_id):
    """TODO: recalculate on every call; empty cart -> BusinessRuleError."""
    raise NotImplementedError


# ---------- Orders ----------

def place_order(customer_id, payment_method):
    """TODO: validate customer, non-empty cart, restaurant open, EVERY item still
    available; calculate bill on the server; create payment via the right
    Payment subclass; snapshot items; save order; log; clear cart LAST."""
    raise NotImplementedError


def get_order(order_id):
    raise NotImplementedError


def get_customer_orders(customer_id):
    """Include cancelled orders."""
    raise NotImplementedError


def update_order_status(order_id, new_status):
    """TODO: only the NEXT status allowed (ConflictError otherwise); unknown
    status handling; COD -> PAID on DELIVERED; log the event."""
    raise NotImplementedError


def cancel_order(order_id):
    """TODO: only PLACED/ACCEPTED (ConflictError otherwise).
    UPI -> REFUNDED, COD -> CANCELLED. Do not recreate the cart. Log it."""
    raise NotImplementedError


# ---------- Reports ----------

def get_summary():
    """TODO: total, delivered, cancelled, pending (any non-terminal) orders and
    revenue = sum of final bills of DELIVERED orders only."""
    raise NotImplementedError
