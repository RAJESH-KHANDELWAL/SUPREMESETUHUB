"""Disabled-by-default WORDPRESS admin registry."""

def status() -> dict:
    return {"platform": "WORDPRESS", "role": "admin", "enabled": False}
