"""Disabled-by-default WORDPRESS access registry."""

def status() -> dict:
    return {"platform": "WORDPRESS", "role": "access", "enabled": False}
