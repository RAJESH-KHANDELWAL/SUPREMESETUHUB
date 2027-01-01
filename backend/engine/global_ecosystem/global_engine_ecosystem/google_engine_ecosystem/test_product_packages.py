"""Offline Google Engine inventory and per-package contracts."""
import json
from pathlib import Path
import shutil
import subprocess

import pytest

from .product_catalog import list_products

ROOT = Path(__file__).resolve().parent
BACKEND = ROOT.parents[3]
PRODUCTS = list_products()
SCOPES = {
    "namespace single": (
        "google_ad_manager_engine_ecosystem",
        "google_admob_engine_ecosystem",
        "google_ads_engine_ecosystem",
        "google_adsense_engine_ecosystem",
        "google_analytics_engine_ecosystem",
        "google_android_enterprise_engine_ecosystem",
        "google_authenticator_engine_ecosystem",
        "google_blogger_engine_ecosystem",
        "google_business_profile_engine_ecosystem",
    ),
    "namespace": (
        "google_android_engine_ecosystem",
        "google_gmail_engine_ecosystem",
        "google_search_console_engine_ecosystem",
    ),
    "namespace optional": (
        "google_chat_engine_ecosystem",
        "google_docs_engine_ecosystem",
        "google_forms_engine_ecosystem",
        "google_meet_engine_ecosystem",
        "google_sheets_engine_ecosystem",
        "google_slides_engine_ecosystem",
        "google_tasks_engine_ecosystem",
        "google_translate_engine_ecosystem",
        "google_youtube_engine_ecosystem",
    ),
    "namespace contract": (
        "google_chrome_engine_ecosystem",
        "google_chromeos_engine_ecosystem",
        "google_classroom_engine_ecosystem",
        "google_cloud_engine_ecosystem",
        "google_earth_engine_ecosystem",
        "google_family_link_engine_ecosystem",
        "google_firebase_engine_ecosystem",
        "google_fit_engine_ecosystem",
        "google_fitbit_engine_ecosystem",
        "google_flights_engine_ecosystem",
        "google_flutter_engine_ecosystem",
        "google_fonts_engine_ecosystem",
        "google_home_engine_ecosystem",
        "google_keep_engine_ecosystem",
        "google_maps_engine_ecosystem",
        "google_maps_platform_engine_ecosystem",
        "google_nest_engine_ecosystem",
        "google_news_engine_ecosystem",
        "google_one_engine_ecosystem",
        "google_pay_engine_ecosystem",
        "google_photos_engine_ecosystem",
        "google_pixel_engine_ecosystem",
        "google_play_engine_ecosystem",
        "google_search_engine_ecosystem",
        "google_shopping_engine_ecosystem",
        "google_sites_engine_ecosystem",
        "google_tensorflow_engine_ecosystem",
        "google_trends_engine_ecosystem",
        "google_tv_engine_ecosystem",
        "google_wallet_engine_ecosystem",
        "google_waze_engine_ecosystem",
        "google_wear_os_engine_ecosystem",
        "google_youtube_kids_engine_ecosystem",
        "google_youtube_music_engine_ecosystem",
    ),
    "folded": (
        "google_admin_sdk_engine_ecosystem",
        "google_contacts_engine_ecosystem",
        "google_gemini_engine_ecosystem",
        "google_identity_oauth_engine_ecosystem",
        "google_people_engine_ecosystem",
        "google_vertex_ai_engine_ecosystem",
    ),
    "pending": (
        "google_ai_studio_engine_ecosystem",
        "google_app_engine_engine_ecosystem",
        "google_appsheet_engine_ecosystem",
        "google_art_and_culture_engine_ecosystem",
        "google_assignments_engine_ecosystem",
        "google_books_engine_ecosystem",
    ),
    "contract": (
        "google_android_management_engine_ecosystem",
        "google_apps_script_engine_ecosystem",
        "google_artifact_registry_engine_ecosystem",
        "google_bigquery_engine_ecosystem",
        "google_cloud_armor_engine_ecosystem",
        "google_cloud_build_engine_ecosystem",
        "google_cloud_cdn_engine_ecosystem",
        "google_cloud_composer_engine_ecosystem",
        "google_cloud_dns_engine_ecosystem",
        "google_cloud_firestore_engine_ecosystem",
        "google_cloud_functions_engine_ecosystem",
        "google_cloud_iam_engine_ecosystem",
        "google_cloud_identity_engine_ecosystem",
        "google_cloud_kms_engine_ecosystem",
        "google_cloud_load_balancing_engine_ecosystem",
        "google_cloud_logging_engine_ecosystem",
        "google_cloud_monitoring_engine_ecosystem",
        "google_cloud_run_engine_ecosystem",
        "google_cloud_sql_engine_ecosystem",
        "google_cloud_storage_engine_ecosystem",
        "google_cloud_vpc_engine_ecosystem",
        "google_colab_engine_ecosystem",
        "google_compute_engine_engine_ecosystem",
        "google_dataflow_engine_ecosystem",
        "google_dataproc_engine_ecosystem",
        "google_developers_engine_ecosystem",
        "google_dialogflow_engine_ecosystem",
        "google_document_ai_engine_ecosystem",
        "google_duo_engine_ecosystem",
        "google_endpoint_management_engine_ecosystem",
        "google_firebase_app_check_engine_ecosystem",
        "google_firebase_app_distribution_engine_ecosystem",
        "google_firebase_authentication_engine_ecosystem",
        "google_firebase_cloud_messaging_engine_ecosystem",
        "google_firebase_crashlytics_engine_ecosystem",
        "google_firebase_hosting_engine_ecosystem",
        "google_firebase_performance_engine_ecosystem",
        "google_firebase_realtime_database_engine_ecosystem",
        "google_firebase_remote_config_engine_ecosystem",
        "google_geocoding_engine_ecosystem",
        "google_groups_engine_ecosystem",
        "google_jamboard_engine_ecosystem",
        "google_kubernetes_engine_engine_ecosystem",
        "google_look_studio_engine_ecosystem",
        "google_looker_engine_ecosystem",
        "google_maps_directions_legacy_engine_ecosystem",
        "google_maps_elevation_engine_ecosystem",
        "google_maps_time_zone_engine_ecosystem",
        "google_merchant_center_engine_ecosystem",
        "google_natural_language_engine_ecosystem",
        "google_places_engine_ecosystem",
        "google_play_books_engine_ecosystem",
        "google_play_console_engine_ecosystem",
        "google_play_console_reporting_engine_ecosystem",
        "google_play_games_engine_ecosystem",
        "google_play_integrity_engine_ecosystem",
        "google_play_services_engine_ecosystem",
        "google_podcasts_engine_ecosystem",
        "google_pub_sub_engine_ecosystem",
        "google_recaptcha_engine_ecosystem",
        "google_recommendations_ai_engine_ecosystem",
        "google_routes_engine_ecosystem",
        "google_safe_browsing_engine_ecosystem",
        "google_secret_manager_engine_ecosystem",
        "google_speech_engine_ecosystem",
        "google_store_engine_ecosystem",
        "google_street_view_engine_ecosystem",
        "google_tag_manager_engine_ecosystem",
        "google_text_to_speech_engine_ecosystem",
        "google_travel_engine_ecosystem",
        "google_vault_engine_ecosystem",
        "google_vertex_ai_search_engine_ecosystem",
        "google_video_intelligence_engine_ecosystem",
        "google_vision_engine_ecosystem",
        "google_voice_engine_ecosystem",
        "google_workspace_marketplace_engine_ecosystem",
        "google_workspace_migrate_engine_ecosystem",
        "google_youtube_analytics_engine_ecosystem",
    ),
}
PROFILES = {folder: flags.split() for flags, folders in SCOPES.items() for folder in folders}
SPECIAL_TESTS = (
    "google_admin_sdk_engine_ecosystem/test_manager.py",
    "google_ai_studio_engine_ecosystem/test.py",
    "google_android_engine_ecosystem/test_manager.py",
    "google_app_engine_engine_ecosystem/test.py",
    "google_appsheet_engine_ecosystem/test.py",
    "google_art_and_culture_engine_ecosystem/test.py",
    "google_assignments_engine_ecosystem/test.py",
    "google_books_engine_ecosystem/test.py",
    "google_calendar_engine_ecosystem/test.py",
    "google_calendar_engine_ecosystem/test_manager.py",
    "google_contacts_engine_ecosystem/test_manager.py",
    "google_drive_engine_ecosystem/test.py",
    "google_drive_engine_ecosystem/test_manager.py",
    "google_gemini_engine_ecosystem/test_manager.py",
    "google_gmail_engine_ecosystem/test_manager.py",
    "google_identity_oauth_engine_ecosystem/test_manager.py",
    "google_people_engine_ecosystem/test_manager.py",
    "google_search_console_engine_ecosystem/test_manager.py",
    "google_vertex_ai_engine_ecosystem/test_manager.py",
    "google_voice_engine_ecosystem/test.py",
)


def test_engine_inventory_matches_core_and_api():
    def index(layer):
        root = BACKEND / layer / "global_ecosystem" / f"global_{layer}_ecosystem" / f"google_{layer}_ecosystem"
        doc = json.loads((root / "product_ecosystem_index.json").read_text(encoding="utf-8"))
        rows = doc["product_ecosystems"]
        by_id = {row["product_id"]: row for row in rows}
        assert len(by_id) == len(rows) == doc["source_offering_count"]
        return by_id

    core, api = index("core"), index("api")
    canonical = {r["product_id"]: r for r in PRODUCTS if r.get("inventory_class") != "SUPPLEMENTAL_ENGINE_NAMESPACE"}
    assert len(PRODUCTS) == 147 and len(canonical) == 129
    assert canonical.keys() == core.keys() == api.keys()
    for key, row in canonical.items():
        for field in ("category", "product_name"):
            assert row[field] == core[key][field] == api[key][field], key
        assert row["core_path"] == core[key]["core_path"]
        assert row["core_folder"] == api[key]["core_folder"] == Path(row["core_path"]).name
        assert row["api_folder"] == api[key]["api_folder"]
    folders = {row["folder"] for row in PRODUCTS}
    assert len(folders) == len(PRODUCTS)
    assert set(PROFILES) | {Path(path).parent.name for path in SPECIAL_TESTS} == folders
    for path in SPECIAL_TESTS:
        assert (ROOT / path).is_file(), path


@pytest.mark.parametrize("row", PRODUCTS, ids=lambda row: row["folder"])
def test_engine_package(row):
    folder = row["folder"]
    package = ROOT / folder
    assert package == ROOT.parents[4] / row["path"]
    for name in ("manager.py", "manager.php", "README.md", "catalog_scope.json"):
        assert (package / name).is_file(), name
    assert row["live_connection_verified"] is False
    data = json.loads((package / "catalog_scope.json").read_text(encoding="utf-8"))
    flags = PROFILES.get(folder, ())
    if not flags:
        return  # Both original product-specific tests are retained.
    product = data["product"]
    assert isinstance(product["name"], str) and product["name"].strip()
    scopes = data["ecosystem"]
    assert "engine" in ([str(x).casefold() for x in scopes] if "folded" in flags else scopes)
    sources = data["official_sources"]
    status = data["mapping_status"]
    assert status
    if "namespace" in flags or "folded" in flags:
        assert sources and "classification_note" in data
        assert data.get("inventory_count") is None
    standard = {"OFFICIAL_TECHNICAL_EVIDENCE_FOUND", "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED",
                "NO_PUBLIC_API_DOCUMENTED", "PRODUCT_RETIRED_OR_MERGED"}
    if "single" in flags:
        assert sources and len(scopes) == 1 and status in standard
    if "pending" in flags:
        assert product["slug"] == folder.removesuffix("_engine_ecosystem")
        assert status in standard and isinstance(sources, list)
        assert not data["execution_boundary"]["live_connection_verified"]
    if "contract" in flags or "optional" in flags:
        assert isinstance(product["slug"], str) and product["slug"].strip()
        assert status in standard | {"NOT_YET_VERIFIED", "REPOSITORY_CONTRACT_ONLY", "LIVE_INTEGRATION_VERIFIED"}
        assert isinstance(sources, list)
        for source in sources:
            assert isinstance(source, dict) and source.get("name")
            assert str(source.get("url", "")).startswith("https://")
        boundary = data.get("execution_boundary")
        if boundary is None and "optional" in flags and "contract" not in flags:
            assert "live_connection_verified" not in data
        else:
            assert boundary["live_connection_verified"] is False


@pytest.mark.skipif(not shutil.which("php"), reason="PHP CLI required")
def test_php_python_engine_inventory():
    code = 'require "manager.php"; echo json_encode(GoogleEngineEcosystemManager::listProducts(), JSON_THROW_ON_ERROR);'
    assert json.loads(subprocess.check_output(["php", "-r", code], cwd=ROOT)) == PRODUCTS
