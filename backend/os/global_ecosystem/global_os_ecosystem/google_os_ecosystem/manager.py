"""Read-only helpers for the Google OS Ecosystem research catalogue."""

import json
from pathlib import Path

CATALOG_PATH = Path(__file__).with_name("catalog.json")


def get_catalog():
    """Return the parsed catalogue without performing network requests."""
    with CATALOG_PATH.open("r", encoding="utf-8") as catalog_file:
        return json.load(catalog_file)


def get_product(product_id):
    """Return one record by stable ID, or None when it is not present."""
    for record in get_catalog().get("records", []):
        if record.get("id") == product_id:
            return record
    return None


def validate_catalog(catalog=None):
    """Return validation errors; an empty list means structural checks passed."""
    data = get_catalog() if catalog is None else catalog
    errors = []
    if not isinstance(data, dict):
        return ["catalog must be an object"]
    records = data.get("records")
    if not isinstance(records, list):
        return ["records must be a list"]
    seen_ids = set()
    for index, record in enumerate(records):
        prefix = f"records[{index}]"
        if not isinstance(record, dict):
            errors.append(f"{prefix} must be an object")
            continue
        for field in ("id", "name", "classification", "status", "purpose", "official_sources"):
            if not record.get(field):
                errors.append(f"{prefix}.{field} is required")
        record_id = record.get("id")
        if record_id in seen_ids:
            errors.append(f"duplicate id: {record_id}")
        if record_id:
            seen_ids.add(record_id)
        sources = record.get("official_sources", [])
        if not isinstance(sources, list) or not sources:
            errors.append(f"{prefix}.official_sources must be a non-empty list")
        elif any(not isinstance(url, str) or not url.startswith("https://") for url in sources):
            errors.append(f"{prefix}.official_sources must contain HTTPS URLs")
    return errors
