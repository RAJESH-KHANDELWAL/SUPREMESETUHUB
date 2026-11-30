"""Loader for the independently sourced official Google product catalogue."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

_CATALOG_PATH = Path(__file__).with_name("official_catalog.json")
GOOGLE_OFFICIAL_PRODUCT_EXTENSIONS: dict[str, dict[str, Any]] = json.loads(
    _CATALOG_PATH.read_text(encoding="utf-8")
)
