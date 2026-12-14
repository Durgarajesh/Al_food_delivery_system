"""Business classes. Convert to JSON-friendly dicts with to_dict() for responses."""

from abc import ABC, abstractmethod


class Customer:
    """customer_id, name, mobile, address."""

    def __init__(self, customer_id, name, mobile, address):
        # TODO: store fields (trim name/address)
        raise NotImplementedError

    def to_dict(self) -> dict:
        raise NotImplementedError


class Restaurant:
    """restaurant_id, name, cuisine, is_open."""

    def __init__(self, restaurant_id, name, cuisine, is_open):
        raise NotImplementedError

    def to_dict(self) -> dict:
        raise NotImplementedError


class MenuItem:
    """item_id, restaurant_id, name, price, food_type, is_available."""

    def __init__(self, item_id, restaurant_id, name, price, food_type, is_available):
        raise NotImplementedError

    def to_dict(self) -> dict:
        raise NotImplementedError


class Cart:
    """One cart per customer. Items are PRIVATE: only change them via methods.

    Suggested internals: self.customer_id, self.restaurant_id (None when empty),
    self.__items = {item_id: quantity}, self.coupon (None when empty).
    """

    def __init__(self, customer_id):
        raise NotImplementedError

    def add_item(self, item, quantity):
        """TODO: one restaurant only (ConflictError), combined qty <= 10
        (BusinessRuleError), same item again -> increase quantity."""
        raise NotImplementedError

    def update_item(self, item_id, quantity):
        """TODO: set new quantity 1-10; item must be in cart."""
        raise NotImplementedError

    def remove_item(self, item_id):
        """TODO: item must be in cart. If cart becomes empty -> reset
        restaurant_id and coupon."""
        raise NotImplementedError

    def clear(self):
        """TODO: empty items, reset restaurant_id and coupon."""
        raise NotImplementedError

    def is_empty(self) -> bool:
        raise NotImplementedError

    def get_items(self) -> dict:
        """Return a COPY of the items so callers cannot modify the private dict."""
        raise NotImplementedError

    def calculate_bill(self, menu_lookup) -> dict:
        """TODO: build lines from items + menu prices, call utils.calculate_bill().
        If the coupon is no longer eligible, remove it and report it."""
        raise NotImplementedError

    def to_dict(self, menu_lookup) -> dict:
        """Item names, unit prices, quantities, line totals, subtotal."""
        raise NotImplementedError


class Payment(ABC):
    """Abstract payment. Never handle real card/UPI PIN data."""

    @abstractmethod
    def process_payment(self, amount: float) -> str:
        """Return the initial payment status."""


class CODPayment(Payment):
    def process_payment(self, amount: float) -> str:
        # TODO: starts as PENDING (becomes PAID on delivery)
        raise NotImplementedError


class UPIPayment(Payment):
    def process_payment(self, amount: float) -> str:
        # TODO: simulated success -> PAID
        raise NotImplementedError


class Order:
    """order_id, customer_id, restaurant_id, item snapshots, bill,
    payment_method, payment_status, status.

    Class variable for the ID counter, class method to generate IDs
    (starts at 1, never reused within a run).
    """

    _next_id = 1   # class variable

    @classmethod
    def generate_id(cls) -> int:
        """TODO: return current counter and increment it."""
        raise NotImplementedError

    def __init__(self, customer_id, restaurant_id, items_snapshot, bill, payment_method, payment_status):
        # TODO: items_snapshot = list of {item_id, name, unit_price, quantity, line_total}
        # copied at order time. Initial status = PLACED.
        raise NotImplementedError

    def to_dict(self) -> dict:
        raise NotImplementedError
