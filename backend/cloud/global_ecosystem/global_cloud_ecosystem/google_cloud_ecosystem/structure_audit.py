"""Audit category and product package files in the Google Cloud catalogue."""
from pathlib import Path
ROOT = Path(__file__).resolve().parent
CATEGORY_REQUIRED = ("README.md", "catalog.json", "manager.py", "manager.php", "test.py")
PRODUCT_REQUIRED = ("README.md", "catalog_scope.json", "manager.py", "manager.php", "test.py")
def audit_structure():
    category_root = ROOT / "categories"
    categories = sorted(p for p in category_root.iterdir() if p.is_dir()) if category_root.is_dir() else []
    products = sorted(p.parent for p in category_root.rglob("catalog_scope.json")) if category_root.is_dir() else []
    missing = {}
    for folder in categories:
        absent = [name for name in CATEGORY_REQUIRED if not (folder / name).is_file()]
        if absent: missing[str(folder.relative_to(ROOT))] = absent
    for folder in products:
        absent = [name for name in PRODUCT_REQUIRED if not (folder / name).is_file()]
        if absent: missing[str(folder.relative_to(ROOT))] = absent
    return {"layer": "CLOUD", "category_count": len(categories), "product_record_count": len(products), "missing": missing, "status": "ok" if not missing else "incomplete"}
if __name__ == "__main__":
    import json
    print(json.dumps(audit_structure(), indent=2))
