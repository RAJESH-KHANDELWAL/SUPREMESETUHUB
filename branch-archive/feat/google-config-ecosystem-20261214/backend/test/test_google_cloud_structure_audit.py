"""Regression tests for Google CLOUD category/product structure discovery."""
from pathlib import Path

from backend.cloud.global_ecosystem.global_cloud_ecosystem.google_cloud_ecosystem import structure_audit


def _write_contract(directory: Path, names: tuple[str, ...]) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    for name in names:
        (directory / name).write_text("{}", encoding="utf-8")


def test_structure_audit_counts_packages_and_ignores_cache_and_hidden_dirs(tmp_path, monkeypatch):
    categories = tmp_path / "categories"
    category = categories / "compute"
    product = category / "virtual-machines"
    _write_contract(category, structure_audit.CATEGORY_REQUIRED)
    _write_contract(product, structure_audit.PRODUCT_REQUIRED)
    (categories / "__pycache__").mkdir()
    (categories / ".generated").mkdir()
    (category / "__pycache__").mkdir()
    (category / ".temporary").mkdir()

    monkeypatch.setattr(structure_audit, "ROOT", tmp_path)
    monkeypatch.setattr(structure_audit, "CATEGORIES", categories)

    result = structure_audit.audit_structure()

    assert result["status"] == "ok"
    assert result["category_count"] == 1
    assert result["product_record_count"] == 1
    assert result["missing"] == {}


def test_structure_audit_reports_missing_required_contract_files(tmp_path, monkeypatch):
    categories = tmp_path / "categories"
    (categories / "compute").mkdir(parents=True)
    monkeypatch.setattr(structure_audit, "ROOT", tmp_path)
    monkeypatch.setattr(structure_audit, "CATEGORIES", categories)

    result = structure_audit.audit_structure()

    assert result["status"] == "incomplete"
    assert result["category_count"] == 1
    assert result["missing"]["compute"] == list(structure_audit.CATEGORY_REQUIRED)
