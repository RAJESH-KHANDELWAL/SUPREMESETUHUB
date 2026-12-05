"""Manifest shape validation for Google product metadata."""
REQUIRED = ("provider", "product_id", "product_name", "category", "availability")


def validate(manifest: dict) -> bool:
    missing = [key for key in REQUIRED if not manifest.get(key)]
    if missing:
        raise ValueError("missing: " + ", ".join(missing))
    if manifest["provider"] != "google":
        raise ValueError("provider mismatch")
    return True
