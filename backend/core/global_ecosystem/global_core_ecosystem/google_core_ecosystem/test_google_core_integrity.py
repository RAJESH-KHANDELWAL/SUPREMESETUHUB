"""Offline regression checks for directory identity, source boundaries and routing."""
import importlib
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

from .product_catalog import list_google_offerings
from .scaffold_google_official_products import (
    SOURCE_INDEX, core_package_name, render_files,
)

ROOT = Path(__file__).resolve().parent


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_policy_directories_are_source_only():
    for role, hosts in {
        "master": ["policies.google.com"] * 3,
        "provider": ["developers.google.com"] * 3 + ["cloud.google.com"],
    }.items():
        folder = ROOT / f"google_{role}_governance_core_ecosystem"
        assert list(folder.iterdir()) == [folder / "README.md"]
        content = (folder / "README.md").read_text(encoding="utf-8")
        urls = re.findall(r"\((https://[^)]+)\)", content)
        assert len(set(urls)) == len(hosts)
        assert sorted(urlsplit(url).hostname for url in urls) == sorted(hosts)


def test_one_directory_folder_per_display_name_and_stable_product_ids():
    entries = read_json(SOURCE_INDEX)["products"]
    packages = {core_package_name(row["folder"]) for row in entries}
    assert len(packages) == len(entries) == 109
    assert not list(ROOT.glob("google_" + "google_*_core_ecosystem"))
    for row in entries:
        name = core_package_name(row["folder"])
        folder = ROOT / name
        assert folder.is_dir(), name
        expected = json.loads(render_files(row)["product_manifest.json"])
        assert expected["core_package"] == name
        assert expected["core_package_id"] == name.upper().replace("_", "-")
        for path in (folder / "product_manifest.json", folder / "ecosystem_manifest.json"):
            if path.exists():
                data = read_json(path)
                assert data["product_id"] == expected["product_id"], name
        if not (folder / "product_manifest.json").is_file():
            continue
        data = read_json(folder / "product_manifest.json")
        assert data["core_package"] == name
        if "canonical_slug" in data:
            status = importlib.import_module(f".{name}.manager", __package__).get_manager().status()
            assert status["product_id"] == data["product_id"]
            assert status["package_id"] == data["core_package_id"] == expected["core_package_id"]
            assert status["product"] == row["display_name"]
            assert status["live_connection_verified"] is False


def test_merged_folders_preserve_public_metadata_access():
    def manager(slug):
        return importlib.import_module(f".google_{slug}_core_ecosystem.manager", __package__)

    for slug in ("assistant", "home", "messages"):
        assert manager(slug).get_product()["product_id"] == "google_" + slug
    wear = manager("wear_os")
    assert wear.load_catalog()["product"]["name"] == wear.get_manager().status()["product"]
    for slug in ("arts_and_culture", "for_developers"):
        product = manager(slug).get_manager()
        assert product.get_product()["core_folder"] == f"google_{slug}_core_ecosystem"
        assert product.capabilities()["declared"] == []
        assert product.status()["success"]
        assert product.manifest()["display_name"] == product.get_product()["product_name"]


def test_availability_and_product_routing_match_runtime():
    inventory = read_json(ROOT / "product_ecosystem_index.json")["product_ecosystems"]
    runtime = {row["id"]: row for row in list_google_offerings()}
    assert len(inventory) == len(runtime) == 129
    for item in inventory:
        row = runtime[item["product_id"]]
        folder = ROOT.parents[4] / item["core_path"]
        manifest = read_json(folder / "ecosystem_manifest.json")
        assert manifest["product_id"] == row["id"]
        assert manifest["availability"] == item["availability"] == row["availability"]
        assert manifest["product_name"] == item["product_name"] == row["name"]
        if not item["api"]:
            assert row["api_available"] is False
            assert item["availability"] != "API_AVAILABLE"
    assert runtime["google_duo"]["availability"] == "REPLACED_BY_GOOGLE_MEET"
    for key in ("google_jamboard", "google_podcasts"):
        assert runtime[key]["availability"] == "DISCONTINUED"
