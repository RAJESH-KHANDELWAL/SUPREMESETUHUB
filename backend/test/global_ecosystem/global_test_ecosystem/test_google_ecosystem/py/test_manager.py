"""Contract tests for the top-level Google ecosystem package."""
from pathlib import Path
from backend.global_ecosystem.google_ecosystem.manager import get_manager


def test_google_ecosystem_root_manager_identity_and_paths():
    manager = get_manager()
    status = manager.status()
    assert status["success"] is True
    assert status["provider"] == "Google"
    assert status["ecosystem"] == "GOOGLE ECOSYSTEM"
    assert status["root_path"] == "backend/global_ecosystem/google_ecosystem"


def test_google_ecosystem_manager_exposes_inventory_and_product_namespaces():
    manager = get_manager()
    inventory = manager.official_inventory()
    namespaces = manager.list_product_namespaces()
    assert inventory["provider"] == "Google"
    assert inventory["single_official_global_total"] is None
    assert len(namespaces) == manager.status()["existing_product_namespace_count"]
    assert namespaces
    assert all(name.startswith("google_") and name.endswith("_ecosystem") for name in namespaces)
    package_root = Path(__file__).resolve().parents[5] / "global_ecosystem/google_ecosystem"
    assert all((package_root / name).is_dir() for name in namespaces)
    assert len(namespaces) == len(set(namespaces))


def test_google_ecosystem_does_not_claim_live_provider_access_by_default():
    status = get_manager().status()
    assert status["live_google_api_discovery_fetched"] is False
    assert status["live_google_product_catalog_fetched"] is False
    assert status["official_source_sync_available"] is True


def test_all_google_product_references():
    from urllib.parse import urlsplit
    from unittest import TestCase

    manager = get_manager()
    hosts = {"google.com", "ai.google.dev", "blog.google", "families.google",
             "blog.youtube", "developer.android.com", "about.appsheet.com"}
    for slug in manager.list_product_namespaces():
        record = manager.product_scope(slug)
        url = urlsplit(record["official_sources"]["reference_url"])
        assert url.scheme == "https"
        assert url.hostname in hosts or url.hostname.endswith(".google.com")
        assert record["reference"]["subject"]
        assert record["reference"]["scope"] in {
            "product_reference", "historical_or_legacy", "related_reference"
        }
        assert set(record["layer_applicability"]) == {
            "CORE", "API", "ENGINE", "DATABASE", "STORAGE", "SERVER", "CLOUD"
        }
    for invalid in ("../", "google_cloud_ecosystem", "google_master_governance_ecosystem"):
        with TestCase().assertRaises(ValueError):
            manager.product_scope(invalid)


def test_google_layer_evidence_matches_status():
    from urllib.parse import urlsplit
    from datetime import datetime

    manager = get_manager()
    coverage = manager.layer_coverage()
    assert len(coverage) == 7
    assert coverage["CORE"] == manager.list_product_namespaces()
    for slug in coverage["CORE"]:
        record = manager.product_scope(slug)
        for layer, state in record["layer_applicability"].items():
            assert state in ("applicable", "unknown")
            assert (slug in coverage[layer]) == (state == "applicable")
        for evidence in record["layer_evidence"].values():
            source = urlsplit(evidence["source_url"])
            assert source.scheme == "https"
            assert source.geturl() == "https://www.googleapis.com/discovery/v1/apis" or source.hostname.endswith(".google.com") or source.hostname in {
                "google.com", "ai.google.dev", "blog.google", "families.google",
                "blog.youtube", "developer.android.com", "about.appsheet.com"
            }
            assert evidence["evidence_note"]
            assert datetime.fromisoformat(evidence["retrieved_at_utc"].replace("Z", "+00:00")).tzinfo
            assert evidence["verification_status"] == "APPLICABLE"


def test_google_read_only_checks():
    from unittest import TestCase
    manager = get_manager()
    calls = []

    def transport(method, url, headers, body, timeout):
        calls.append((method, url, body))
        return response

    for name, resource, result, suffix in [
        ("gmail", None, {"emailAddress": "fixture@example.invalid"}, "/users/me/profile?fields=emailAddress"),
        ("drive", None, {"kind": "drive#about"}, "/about?fields=kind"),
        ("compute_engine", "test-project", {"name": "test-project"}, "/projects/test-project?fields=name"),
        ("cloud_storage", "test-bucket", {"name": "test-bucket"}, "/b/test-bucket?fields=name"),
    ]:
        slug = "google_" + name + "_ecosystem"
        for code, body, valid in [(200, result, True), (200, {}, False), (403, result, False)]:
            response = {"status_code": code, "body": body}
            output = manager.check_access(slug, lambda: "fixture", resource=resource, transport=transport)
            assert output == {"slug": slug, "verified": valid, "status_code": code}
            assert calls[-1][0] == "GET" and calls[-1][1].endswith(suffix) and calls[-1][2] is None
    for name in ("cloud_storage", "compute_engine", "jamboard"):
        with TestCase().assertRaises(ValueError):
            manager.check_access("google_" + name + "_ecosystem", lambda: "fixture",
                                 resource="../", transport=transport)
    assert len(calls) == 12


def test_google_access_checks_refuse_redirects_and_timeouts():
    from unittest.mock import patch
    from backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem import transport

    manager = get_manager()
    with patch.object(transport, "build_opener") as build:
        build.return_value.open.side_effect = TimeoutError
        result = manager.check_access("google_drive_ecosystem", lambda: "fixture")
        assert result == {"slug": "google_drive_ecosystem", "status_code": 0, "verified": False}
        build.return_value.open.assert_called_once()
        handler = build.call_args.args[0]
        for code in (301, 302, 303, 307, 308):
            assert handler.redirect_request(None, None, code, "", {}, "https://example.invalid/") is None


def test_complete_directory_and_offline_audit():
    import json
    manager = get_manager()
    root = Path(manager.ROOT_PATH)
    directory = json.loads((root / "google_official_data/google_api_discovery_directory.json").read_text())
    records = directory["items"]
    assert len(records) == len({r["id"] for r in records}) == directory["count"] > 0
    assert len({r["name"] for r in records}) == directory["unique_api_names"]
    for item in records:
        assert item["id"] == item["name"] + ":" + item["version"]
        assert item["discoveryRestUrl"].startswith("https://")
    report = manager.audit_all()
    assert [r["slug"] for r in report["products"]] == manager.list_product_namespaces()
    assert not set(report["counts"]) - {"historical_or_legacy", "no_metadata_check", "not_configured"}
    assert report["mapped_products"] > 0
    assert all(not r["verified"] for r in report["products"])


def test_explicit_batch_does_not_disclose_provider_data():
    import json
    from backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem.client import METADATA_GETS
    from unittest import TestCase
    manager = get_manager()
    calls = []

    def send(method, url, headers, body, timeout):
        assert method == "GET" and body is None
        calls.append(url)
        field = url.split("?fields=")[1]
        return {"status_code": 200, "body": {field: "privateID"}}

    def broken():
        raise RuntimeError("privateToken")

    providers = {slug: lambda: "privateToken" for slug in METADATA_GETS}
    resources = {slug: "/".join(["privateID"] * url.count("{}"))
                 for slug, (url, _) in METADATA_GETS.items()}
    providers["google_gmail_ecosystem"] = broken
    result = manager.audit_all(providers=providers, resources=resources, transport=send)
    assert len(calls) == result["counts"]["verified"] == len(METADATA_GETS)
    assert result["counts"]["input_or_provider_error"] == 1
    assert "private" not in json.dumps(result)
    for slug in METADATA_GETS:
        with TestCase().assertRaises(ValueError):
            manager.check_access(slug, lambda: "fixture", resource="../unsafe", transport=send)
    assert len(calls) == len(METADATA_GETS)
