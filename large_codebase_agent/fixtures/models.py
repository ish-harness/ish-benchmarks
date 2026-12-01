"""Data models for accounts, line items, and invoice artifacts."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class DiscountTier(str, Enum):
    STANDARD = "standard"
    BRONZE = "bronze"
    SILVER = "silver"
    GOLD = "gold"
    ENTERPRISE = "enterprise"


@dataclass
class Account:
    account_id: str
    name: str
    tier: DiscountTier
    is_active: bool = True
    credit_balance: float = 0.0


@dataclass
class LineItem:
    sku: str
    description: str
    unit_price: float
    quantity: int


@dataclass
class Invoice:
    invoice_id: str
    account_id: str
    items: list[LineItem]
    subtotal: float
    discount_amount: float
    tax_amount: float
    total: float
    status: str = "pending"
