import json
from pathlib import Path
def test_manifest_domain():
    data = json.loads((Path(__file__).parents[1] / "ecosystem_manifest.json").read_text())
    assert data["domain_id"] == "individual_food_non_alcoholic_beverages"
    assert data["coicop_2018_division"] == "01"
