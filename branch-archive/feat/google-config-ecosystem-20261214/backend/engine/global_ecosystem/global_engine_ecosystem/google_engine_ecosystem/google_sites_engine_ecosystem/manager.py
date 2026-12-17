"""Read-only manager for this product's official-source scope."""
import json
from pathlib import Path
CATALOG=Path(__file__).with_name("catalog_scope.json")
def load_catalog(): return json.loads(CATALOG.read_text(encoding="utf-8"))
if __name__=="__main__":
 d=load_catalog(); print(f"{d['product']['name']}: {d['mapping_status']}")
