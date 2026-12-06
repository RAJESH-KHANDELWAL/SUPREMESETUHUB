import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_global_supreme_catalog_has_consistent_unique_entry_counts():
    catalog = json.loads((ROOT / "GLOBAL_SUPREME_ECOSYSTEM_CATALOG.json").read_text(encoding="utf-8"))
    entries = [entry for section in catalog["sections"] for entry in section["entries"]]
    unique_ids = {entry["entry_id"] for entry in entries}
    assert catalog["counts"]["section_count"] == len(catalog["sections"])
    assert catalog["counts"]["unique_catalogue_entries"] == len(unique_ids)
    assert len(entries) == catalog["counts"]["source_numbered_entries"]
    assert catalog["expansion"]["current_unique_entries"] == len(unique_ids)


def test_master_list_declares_global_engine_core():
    master_list = (ROOT / "GLOBAL_SUPREME_ECOSYSTEM_MASTER_LIST.md").read_text(encoding="utf-8")
    assert "19. Global Engine Core" in master_list
