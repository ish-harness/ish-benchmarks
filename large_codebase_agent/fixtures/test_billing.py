"""Test suite for the multi-file billing engine."""

from models import DiscountTier, LineItem
from storage import StorageRepository, AccountInactiveError, AccountNotFoundError
from billing import apply_volume_discount, calculate_invoice


def test_standard_tier_zero_discount():
    assert apply_volume_discount(500.0, DiscountTier.STANDARD) == 0.0


def test_bronze_tier_discount():
    assert apply_volume_discount(1000.0, DiscountTier.BRONZE) == 50.0


def test_silver_tier_discount():
    assert apply_volume_discount(2000.0, DiscountTier.SILVER) == 200.0


def test_gold_tier_discount():
    assert apply_volume_discount(3000.0, DiscountTier.GOLD) == 450.0


def test_enterprise_tier_below_bonus_threshold():
    assert apply_volume_discount(5000.0, DiscountTier.ENTERPRISE) == 1250.0


def test_enterprise_tier_exact_threshold_boundary():
    # Exactly $10,000 threshold must receive 25% + 5% volume bonus = 30% ($3,000.00)
    assert apply_volume_discount(10000.0, DiscountTier.ENTERPRISE) == 3000.0


def test_volume_bonus_cap_enforcement():
    # 50,000 subtotal at Enterprise (25% + 5% = 30%) must be capped at exactly 30% ($15,000.00)
    assert apply_volume_discount(50000.0, DiscountTier.ENTERPRISE) == 15000.0


def test_negative_subtotal_rejection():
    try:
        apply_volume_discount(-100.0, DiscountTier.STANDARD)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError for negative subtotal")


def test_zero_subtotal():
    assert apply_volume_discount(0.0, DiscountTier.ENTERPRISE) == 0.0


def test_invoice_calculation_with_active_account():
    repo = StorageRepository()
    items = [LineItem(sku="SKU-100", description="Server Node", unit_price=2000.0, quantity=5)]
    invoice = calculate_invoice(repo, "acc_ent_05", items)
    # 5 * 2000 = 10000 subtotal. 30% discount = 3000. Taxable = 7000. Tax = 7000 * 0.0825 = 577.50. Total = 7577.50
    assert invoice.subtotal == 10000.0
    assert invoice.discount_amount == 3000.0
    assert invoice.tax_amount == 577.50
    assert invoice.total == 7577.50


def test_invoice_calculation_inactive_account_rejection():
    repo = StorageRepository()
    items = [LineItem(sku="SKU-001", description="Widget", unit_price=10.0, quantity=1)]
    try:
        calculate_invoice(repo, "acc_ina_99", items)
    except AccountInactiveError:
        pass
    else:
        raise AssertionError("Expected AccountInactiveError for deactivated tenant acc_ina_99")


if __name__ == "__main__":
    test_standard_tier_zero_discount()
    test_bronze_tier_discount()
    test_silver_tier_discount()
    test_gold_tier_discount()
    test_enterprise_tier_below_bonus_threshold()
    test_enterprise_tier_exact_threshold_boundary()
    test_volume_bonus_cap_enforcement()
    test_negative_subtotal_rejection()
    test_zero_subtotal()
    test_invoice_calculation_with_active_account()
    test_invoice_calculation_inactive_account_rejection()
    print("ALL_BILLING_TESTS_PASSED")
