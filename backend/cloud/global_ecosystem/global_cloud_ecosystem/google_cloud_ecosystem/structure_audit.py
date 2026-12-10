"""Audit Google Cloud category and product-record package contracts."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CATEGORIES = ROOT / "categories"
CATEGORY_REQUIRED = ("README.md", "catalog.json", "manager.py", "manager.php", "test.py")
PRODUCT_REQUIRED = ("README.md", "catalog_scope.json", "manager.py", "manager.php", "test.py")


def _package_directories(parent: Path):
    """Return real package directories, excluding interpreter/cache artifacts."""
    if not parent.is_dir():
        return []
    return sorted(
        path for path in parent.iterdir()
        if path.is_dir() and not path.name.startswith(".") and path.name != "__pycache__"
    )


def audit_structure():
    category_dirs = _package_directories(CATEGORIES)
    missing = {}
    product_count = 0
    for category in category_dirs:
        absent = [name for name in CATEGORY_REQUIRED if not (category / name).is_file()]
        if absent:
            missing[category.relative_to(ROOT).as_posix()] = absent
        products = _package_directories(category)
        product_count += len(products)
        for product in products:
            absent = [name for name in PRODUCT_REQUIRED if not (product / name).is_file()]
            if absent:
                missing[product.relative_to(ROOT).as_posix()] = absent
    return {
        "layer": "CLOUD",
        "category_count": len(category_dirs),
        "product_record_count": product_count,
        "category_required_files": list(CATEGORY_REQUIRED),
        "product_required_files": list(PRODUCT_REQUIRED),
        "missing": missing,
        "status": "ok" if category_dirs and not missing else "incomplete",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_structure(), indent=2))
