"""Disabled-by-default WEBPRESS admin registry."""

def status() -> dict:
    return {"platform": "WEBPRESS", "role": "admin", "enabled": False}
