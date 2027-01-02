"""Product namespace index shared with the Python and PHP managers."""
import json
from pathlib import Path

GOOGLE_PRODUCT_ECOSYSTEMS = tuple(
    json.loads(Path(__file__).with_name("namespace_classification.json").read_text(encoding="utf-8"))["products"]
)

__all__ = ["GOOGLE_PRODUCT_ECOSYSTEMS"]
