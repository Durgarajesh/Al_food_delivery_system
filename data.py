"""Seed data and the single source of truth for in-memory state.

Everything here resets when the server restarts. Do NOT duplicate this state
in other files - services/models should read and modify these structures.
"""

# Allowed values (tuples = fixed, immutable)
PAYMENT_METHODS = ("COD", "UPI")
ORDER_STATUSES = ("PLACED", "ACCEPTED", "PREPARING", "OUT_FOR_DELIVERY", "DELIVERED", "CANCELLED")
# TODO: define the normal status flow (tuple) used to validate "next status only"

LOG_FILE = "orders.log"

# ---- Seed data (fictional assignment values, INR) ----
# TODO: decide: plain dicts, or Restaurant / MenuItem objects built from these?
RESTAURANT_SEED = [
    {"restaurant_id": 101, "name": "Spice Kitchen", "cuisine": "Indian",  "is_open": True},
    {"restaurant_id": 102, "name": "Pizza Corner",  "cuisine": "Italian", "is_open": True},
    {"restaurant_id": 103, "name": "Green Bowl",    "cuisine": "Healthy", "is_open": False},
]

MENU_SEED = [
    {"item_id": 1001, "restaurant_id": 101, "name": "Chicken Biryani",  "price": 220, "food_type": "Non-veg", "is_available": True},
    {"item_id": 1002, "restaurant_id": 101, "name": "Paneer Biryani",   "price": 180, "food_type": "Veg",     "is_available": True},
    {"item_id": 1003, "restaurant_id": 101, "name": "Gulab Jamun",      "price": 60,  "food_type": "Veg",     "is_available": True},
    {"item_id": 2001, "restaurant_id": 102, "name": "Margherita Pizza", "price": 250, "food_type": "Veg",     "is_available": True},
    {"item_id": 2002, "restaurant_id": 102, "name": "Garlic Bread",     "price": 120, "food_type": "Veg",     "is_available": True},
    {"item_id": 2003, "restaurant_id": 102, "name": "Chicken Pizza",    "price": 320, "food_type": "Non-veg", "is_available": False},
    {"item_id": 3001, "restaurant_id": 103, "name": "Veg Salad",        "price": 150, "food_type": "Veg",     "is_available": True},
]

# ---- Live state (starts empty except restaurants/menu) ----
restaurants = {}   # restaurant_id -> Restaurant (or dict)
menu_items = {}    # item_id -> MenuItem (or dict)
customers = {}     # customer_id -> Customer
carts = {}         # customer_id -> Cart   (one cart per customer)
orders = {}        # order_id -> Order


def load_seed_data():
    """TODO: populate `restaurants` and `menu_items` from the seed lists.
    Call once at startup. Also useful for a reset helper in tests."""
    raise NotImplementedError


def unique_cuisines():
    """TODO: return a set of unique cuisines (demonstrates set usage)."""
    raise NotImplementedError
