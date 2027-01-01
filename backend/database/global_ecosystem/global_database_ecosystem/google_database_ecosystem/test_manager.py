"""Shared regression checks for every Google Database product package."""
import json
from pathlib import Path
import runpy
import subprocess

import pytest

ROOT = Path(__file__).resolve().parent
PRODUCTS = """
ad_manager admin_sdk admob ads adsense analytics android android_enterprise
authenticator blogger business_profile calendar chat chrome chromeos classroom
cloud contacts docs drive earth family_link firebase fit fitbit flights flutter
fonts forms gemini gmail home identity_oauth keep maps maps_platform meet nest
news one pay people photos pixel play search_console search sheets shopping
sites slides tasks tensorflow translate trends tv vertex_ai voice wallet waze
wear_os youtube youtube_kids youtube_music
""".split()


def php(path):
    return subprocess.run(["php", str(path)], capture_output=True, text=True, check=True).stdout


def test_manager_contract():
    status = runpy.run_path(str(ROOT / "manager.py"))["status"]()
    assert status == json.loads(php(ROOT / "manager.php"))
    assert status["provider"] == "Google"
    assert status["layer"] == "DATABASE"
    assert status["manager_pair_present"]
    assert status["live_connection_verified"] is False
    assert status["product_namespace_directory_count"] == len(PRODUCTS)
    assert len(set(PRODUCTS)) == len(PRODUCTS)


@pytest.mark.parametrize("slug", PRODUCTS)
def test_database_product(slug):
    directory = ROOT / f"google_{slug}_database_ecosystem"
    scope = json.loads((directory / "catalog_scope.json").read_text(encoding="utf-8"))
    assert runpy.run_path(str(directory / "manager.py"))["load_catalog"]() == scope
    assert scope["product"]["slug"] == slug
    name = scope["product"]["name"]
    assert name.strip()
    assert scope["ecosystem"] == ["database"]
    assert scope["official_sources"]
    assert all(source["url"].startswith("https://") for source in scope["official_sources"])
    assert scope["mapping_status"] == "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED"
    assert php(directory / "manager.php") == f"{name}: {scope['mapping_status']}\n"
