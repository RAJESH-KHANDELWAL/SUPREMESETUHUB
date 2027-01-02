"""Business quotation calculation in minor currency units."""
from .work import SERVICES

def estimate(service: str, quantity: int, unit_price: int, currency: str) -> dict:
    if service not in SERVICES:
        raise ValueError("Unsupported service")
    if type(quantity) is not int or quantity <= 0 or type(unit_price) is not int or unit_price < 0:
        raise ValueError("Invalid quantity or price")
    if not isinstance(currency, str) or len(currency) != 3 or not currency.isascii() or not currency.isalpha():
        raise ValueError("Currency must be a three-letter code")
    return {"service": service, "currency": currency.upper(), "subtotal_minor": quantity * unit_price, "status": "estimate"}
