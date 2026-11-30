"""Validation contract for Google People Core manifest metadata."""
REQUIRED = ("provider", "product_id", "product_name", "category", "availability")


def validate(manifest: dict) -> bool:
    missing = [field for field in REQUIRED if not manifest.get(field)]
    if missing:
        raise ValueError("missing required manifest fields: " + ", ".join(missing))
    if manifest["provider"] != "google":
        raise ValueError("provider mismatch")
    if manifest["product_id"] != "contacts":
        raise ValueError("Google People Core must map to canonical contacts offering")
    return True
