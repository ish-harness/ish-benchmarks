"""Account repository and data storage layer."""

from typing import Optional
from models import Account, DiscountTier


class AccountNotFoundError(Exception):
    """Raised when an account ID cannot be resolved in persistent storage."""


class AccountInactiveError(Exception):
    """Raised when an operation is attempted against a deactivated account."""


class StorageRepository:
    """Mock repository providing account lookups and invoice persistence."""

    def __init__(self) -> None:
        self._accounts: dict[str, Account] = {
            "acc_std_01": Account("acc_std_01", "Acme Retail", DiscountTier.STANDARD, is_active=True),
            "acc_brz_02": Account("acc_brz_02", "Beta Logistics", DiscountTier.BRONZE, is_active=True),
            "acc_slv_03": Account("acc_slv_03", "Cyber Dyne", DiscountTier.SILVER, is_active=True),
            "acc_gld_04": Account("acc_gld_04", "Delta Aerospace", DiscountTier.GOLD, is_active=True),
            "acc_ent_05": Account("acc_ent_05", "Enterprise Global", DiscountTier.ENTERPRISE, is_active=True),
            "acc_ina_99": Account("acc_ina_99", "Inactive Tenant", DiscountTier.STANDARD, is_active=False),
        }
        self._invoices: dict[str, dict] = {}

    def get_account(self, account_id: str) -> Account:
        if account_id not in self._accounts:
            raise AccountNotFoundError(f"Account '{account_id}' not found.")
        acc = self._accounts[account_id]
        if not acc.is_active:
            raise AccountInactiveError(f"Account '{account_id}' is inactive.")
        return acc

    def save_invoice(self, invoice_id: str, data: dict) -> None:
        self._invoices[invoice_id] = data
