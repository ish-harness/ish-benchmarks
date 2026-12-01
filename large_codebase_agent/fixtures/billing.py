"""Billing calculation engine."""

from typing import Optional
from config import TAX_RATE, VOLUME_BONUS_THRESHOLD, MAX_DISCOUNT_PERCENT
from models import Account, DiscountTier, Invoice, LineItem
from storage import StorageRepository, AccountNotFoundError, AccountInactiveError


def calculate_tier_discount_rate(tier: DiscountTier) -> float:
    rates = {
        DiscountTier.STANDARD: 0.0,
        DiscountTier.BRONZE: 0.05,
        DiscountTier.SILVER: 0.10,
        DiscountTier.GOLD: 0.15,
        DiscountTier.ENTERPRISE: 0.25,
    }
    return rates.get(tier, 0.0)


def apply_volume_discount(subtotal: float, tier: DiscountTier) -> float:
    """Calculate the discount amount for a given subtotal and tier.
    
    Rules:
    - Subtotal must be non-negative (raise ValueError if negative).
    - Base discount rate depends on tier (STANDARD: 0%, BRONZE: 5%, SILVER: 10%, GOLD: 15%, ENTERPRISE: 25%).
    - If subtotal is greater than or equal to VOLUME_BONUS_THRESHOLD ($10,000.00), an additional 5% volume bonus is applied.
    - Total discount cannot exceed MAX_DISCOUNT_PERCENT (30% of subtotal).
    """
    if subtotal < 0:
        raise ValueError("Subtotal cannot be negative")
    if subtotal == 0:
        return 0.0

    base_rate = calculate_tier_discount_rate(tier)
    # Defect: strictly greater than checks misses exact boundary threshold ($10,000.00)
    bonus = 0.05 if subtotal > VOLUME_BONUS_THRESHOLD else 0.0
    discount = subtotal * (base_rate + bonus)
    # Defect: Missing maximum discount ceiling cap (MAX_DISCOUNT_PERCENT)
    return round(discount, 2)


def calculate_invoice(
    repo: StorageRepository,
    account_id: str,
    items: list[LineItem],
) -> Invoice:
    account = repo.get_account(account_id)
    if not items:
        return Invoice(
            invoice_id=f"inv_{account_id}_empty",
            account_id=account_id,
            items=[],
            subtotal=0.0,
            discount_amount=0.0,
            tax_amount=0.0,
            total=0.0,
        )

    subtotal = sum(item.unit_price * item.quantity for item in items)
    discount_amount = apply_volume_discount(subtotal, account.tier)
    taxable_subtotal = max(0.0, subtotal - discount_amount)
    tax_amount = round(taxable_subtotal * TAX_RATE, 2)
    total = round(taxable_subtotal + tax_amount, 2)

    return Invoice(
        invoice_id=f"inv_{account_id}",
        account_id=account_id,
        items=items,
        subtotal=round(subtotal, 2),
        discount_amount=discount_amount,
        tax_amount=tax_amount,
        total=total,
    )
