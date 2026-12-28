"""Bada Business product and service catalog.

Catalog entries do not establish current availability or pricing.
"""
from ..referrals import list_owner_referrals

PRODUCT_IDS = ("lfp_digital", "idea_to_ipo", "cash_growth_profit", "business_tales", "digital_dukan")


def list_products() -> list[dict[str, str]]:
    """Return product and service destinations from the owner-only registry."""
    records = {record["id"]: record for record in list_owner_referrals()}
    return [records[product_id] for product_id in PRODUCT_IDS if product_id in records]


__all__ = ["PRODUCT_IDS", "list_products"]
