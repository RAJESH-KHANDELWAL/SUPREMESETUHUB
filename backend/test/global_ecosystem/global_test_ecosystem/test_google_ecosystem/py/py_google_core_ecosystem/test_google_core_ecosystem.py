from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem import (
    GoogleCoreEcosystemService,
    GoogleCoreOrchestrator,
    GoogleCorePolicy,
    TenantContext,
    get_google_core_catalog,
    google_domain_summary,
)
from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.google_drive_core_ecosystem.service import (
    GoogleDriveCoreService,
)


def test_google_core_catalog_has_23_registered_product_families():
    catalog = get_google_core_catalog()
    assert catalog["ecosystem_id"] == "GOOGLE-CORE-ECOSYSTEM"
    assert len(catalog["children"]) == 23


def test_google_core_orchestrator_reports_catalog_not_live_connections():
    health = GoogleCoreOrchestrator().health()
    assert health["product_family_count"] == 23
    assert health["domain_count"] == 19
    assert health["runtime_offering_count"] == 129
    assert health["live_connections_verified"] == 0
    assert health["api_calls_performed"] == 0


def test_google_domain_inventory_covers_all_existing_runtime_offerings():
    summary = google_domain_summary()
    assert summary["domain_count"] == 19
    assert summary["offering_count"] == 129
    assert summary["assigned_offering_count"] == 129
    assert len(summary["domains"]) == 19
    assert sum(item["offering_count"] for item in summary["domains"]) == 129


def test_product_core_service_exposes_drive_capabilities_without_api_calls():
    service = GoogleDriveCoreService()
    status = service.status()
    assert status["ecosystem_id"] == "GOOGLE-DRIVE-CORE-ECOSYSTEM"
    assert status["api_transport_in_core"] is False
    assert status["live_connection_verified"] is False
    assert service.capabilities()["count"] > 0


def test_capability_policy_requires_tenant_context_and_registered_capability():
    service = GoogleDriveCoreService()
    capability = service.capabilities()["capabilities"][0]["name"]
    denied = service.authorize_capability(capability, None)
    assert denied["success"] is False
    assert denied["status"] == "POLICY_DENIED"
    allowed = service.authorize_capability(
        capability, TenantContext(tenant_id="tenant-test", actor_id="user-test")
    )
    assert allowed["success"] is True
    assert allowed["status"] == "CORE_POLICY_PASSED_API_AUTH_STILL_REQUIRED"
    assert allowed["data"]["api_call_performed"] is False


def test_google_core_service_does_not_claim_live_connection():
    status = GoogleCoreEcosystemService().status()
    assert status["module_count"] == 23
    assert status["domain_count"] == 19
    assert status["runtime_offering_count"] == 129
    assert status["live_connection_verified"] is False


def test_google_core_inventory_includes_all_existing_google_runtime_offerings():
    summary = GoogleCoreOrchestrator().offerings()
    assert summary["offering_count"] == 129
    assert summary["mapped_count"] + summary["specialized_review_count"] == 129
    assert all("availability" in item for item in summary["offerings"])
    assert all("core_family_id" in item for item in summary["offerings"])


def test_product_information_only_entries_are_not_claimed_as_api_connections():
    offerings = GoogleCoreOrchestrator().offerings()["offerings"]
    informational = [item for item in offerings if item["integration_mode"] == "PRODUCT_INFORMATION_ONLY"]
    assert informational
    assert all(item["api_available"] is False for item in informational)


def test_all_23_google_product_core_services_are_importable_and_catalog_backed():
    from importlib import import_module
    products = [
        "google_admin_sdk", "google_ads", "google_analytics", "google_business_profile",
        "google_calendar", "google_chat", "google_cloud", "google_contacts", "google_docs",
        "google_drive", "google_firebase", "google_forms", "google_gemini", "google_gmail",
        "google_identity_oauth", "google_maps_platform", "google_meet", "google_people",
        "google_search_console", "google_sheets", "google_slides", "google_vertex_ai", "google_youtube",
    ]
    root = "backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem"
    assert len(products) == 23
    for product in products:
        module = import_module(f"{root}.{product}_core_ecosystem.service")
        service_types = [
            value for value in vars(module).values()
            if isinstance(value, type) and value.__module__ == module.__name__
        ]
        assert service_types, product
        status = service_types[0]().status()
        assert status["core_layer"] == "GOOGLE_CORE"
        assert status["live_connection_verified"] is False


def test_legacy_gmail_core_import_points_to_shared_product_core_service():
    from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.gmail_core import GoogleGmailCoreService
    assert GoogleGmailCoreService().status()["ecosystem_id"] == "GOOGLE-GMAIL-CORE-ECOSYSTEM"

def test_all_109_official_directory_packages_have_a_valid_core_file_contract():
    import json
    from pathlib import Path

    repo_root = Path(__file__).resolve().parents[7]
    core_root = (
        repo_root
        / "backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem"
    )
    inventory_path = (
        repo_root
        / "backend/global_ecosystem/google_ecosystem/google_official_data/google_products_folder_index.json"
    )
    inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
    products = inventory["products"]

    assert inventory["folder_count"] == 109
    assert len(products) == 109
    from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.scaffold_google_official_products import core_package_name

    seen_folders = set()

    for product in products:
        slug = product["folder"]
        package_folder = core_package_name(slug)
        assert package_folder not in seen_folders, package_folder
        seen_folders.add(package_folder)

        package_path = core_root / package_folder
        assert package_path.is_dir(), product["display_name"]
        assert (package_path / "README.md").is_file(), product["display_name"]
        assert (package_path / "manager.py").is_file(), product["display_name"]
        assert (package_path / "manager.php").is_file(), product["display_name"]

        # The Python and PHP package entry points must identify the same
        # directory-listed product. This is an identity parity check, not
        # proof that either manager performs API calls or has live access.
        python_manager = (package_path / "manager.py").read_text(encoding="utf-8")
        php_manager = (package_path / "manager.php").read_text(encoding="utf-8")
        metadata_files = (
            "product_manifest.json",
            "ecosystem_manifest.json",
            "catalog_scope.json",
        )
        present_metadata = [
            package_path / name
            for name in metadata_files
            if (package_path / name).is_file()
        ]
        metadata_documents = []
        for metadata_path in present_metadata:
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
            assert isinstance(metadata, dict), str(metadata_path)
            metadata_documents.append((metadata_path.name, metadata))

        # Packages may declare identity directly in both language managers
        # or through one shared metadata document consumed by both managers.
        # Do not require a manifest where the package uses inline identity.
        display_name = product["display_name"]
        product_slug = slug.casefold()

        def contains_product_identity(value):
            if isinstance(value, dict):
                return any(contains_product_identity(item) for item in value.values())
            if isinstance(value, list):
                return any(contains_product_identity(item) for item in value)
            if isinstance(value, str):
                normalized = value.casefold()
                return normalized == display_name.casefold() or normalized == product_slug
            return False

        # Some directory labels are consumer-facing aliases while the package
        # uses its canonical product name/slug (for example, Google Translate
        # and Google Cloud Translation). Require matching identity in both
        # managers, either inline or through a shared declared metadata file.
        python_identity = (
            display_name.casefold() in python_manager.casefold()
            or product_slug in python_manager.casefold()
        )
        php_identity = (
            display_name.casefold() in php_manager.casefold()
            or product_slug in php_manager.casefold()
        )
        direct_identity = python_identity and php_identity
        identity_metadata = [
            name for name, metadata in metadata_documents
            if contains_product_identity(metadata)
        ]
        metadata_identity = any(
            name in python_manager and name in php_manager
            for name in identity_metadata
        )
        assert direct_identity or metadata_identity, display_name

