"""Custom exceptions raised by business code (models/services/utils).

main.py translates them into HTTP responses:
    NotFoundError     -> 404
    BusinessRuleError -> 400
    ConflictError     -> 409
(422 comes from Pydantic automatically.)
"""


class NotFoundError(Exception):
    """Unknown customer, restaurant, item or order."""


class BusinessRuleError(Exception):
    """Invalid operation: empty cart, ineligible coupon, quantity > 10 combined..."""


class ConflictError(Exception):
    """Duplicate customer, unavailable item, closed restaurant, mixed-restaurant
    cart, invalid status transition."""
