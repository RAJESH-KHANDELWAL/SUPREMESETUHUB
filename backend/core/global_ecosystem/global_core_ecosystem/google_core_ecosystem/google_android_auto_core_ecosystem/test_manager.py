"""Contract tests for the Android Auto Google Core manager."""
import json
from pathlib import Path

from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.google_android_auto_core_ecosystem.manager import get_manager


PACKAGE_DIR = Path(__file__).parent


def test_python_manager_identity_matches_manifest():
    manifest = json.loads((PACKAGE_DIR / "product_manifest.json").read_text(encoding="utf-8"))
    status = get_manager().status()

    assert manifest["canonical_slug"] == "android_auto"
    assert status["product_id"] == manifest["canonical_slug"]
    assert status["package_id"] == manifest["core_package_id"]
    assert status["product"] == manifest["display_name"]
    assert status["live_connection_verified"] is False


def test_php_manager_declares_separate_product_and_package_ids():
    source = (PACKAGE_DIR / "manager.php").read_text(encoding="utf-8")

    assert "public const PRODUCT_ID = \"android_auto\";" in source
    assert "public const PACKAGE_ID = \"GOOGLE-ANDROID-AUTO-CORE-ECOSYSTEM\";" in source
    assert "'product_id' => self::PRODUCT_ID" in source
    assert "'package_id' => self::PACKAGE_ID" in source
