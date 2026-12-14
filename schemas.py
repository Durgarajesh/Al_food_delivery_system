"""Pydantic request models (validation -> 422 automatically).

Hints: use StrictInt and Field(ge=..., le=...) for quantities/IDs so 2.5 and
"2" are rejected; use Field(gt=0) for IDs; add validators for blank text.
"""

from typing import Optional

from pydantic import BaseModel, Field, StrictInt  # noqa: F401


class CustomerCreate(BaseModel):
    customer_id: int          # TODO: strict, positive
    name: str                 # TODO: min 3 chars after trim
    mobile: str               # TODO: exactly 10 digits
    address: str              # TODO: not blank


class CartItemRequest(BaseModel):
    item_id: int              # TODO: strict, positive
    quantity: int             # TODO: strict, 1..10


class CartRemoveRequest(BaseModel):
    item_id: int              # TODO: strict, positive


class CouponRequest(BaseModel):
    coupon_code: str          # TODO: not blank


class OrderCreate(BaseModel):
    customer_id: int          # TODO: strict, positive
    payment_method: str       # TODO: must be one of PAYMENT_METHODS


class StatusUpdate(BaseModel):
    status: str               # TODO: unknown value -> decide 409 vs 422
