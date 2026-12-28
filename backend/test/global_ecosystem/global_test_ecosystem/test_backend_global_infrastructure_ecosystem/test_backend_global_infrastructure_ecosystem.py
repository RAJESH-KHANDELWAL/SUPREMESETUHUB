"""BACKEND GLOBAL INFRASTRUCTURE ECOSYSTEM regression tests."""
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.manager import get_manager

def test_manager_contract():
    report = get_manager().health()
    assert report["name"] == "BACKEND GLOBAL INFRASTRUCTURE ECOSYSTEM"
    assert isinstance(report.get("checks"), dict)
    assert report["expected_domain_count"] > 0
    assert report["provider_operations_enabled"] is False


from backend.core.global_ecosystem.global_core_ecosystem.global_infrastructure_core_ecosystem import GlobalInfrastructureCoreService
from backend.engine.global_ecosystem.global_engine_ecosystem.global_infrastructure_engine_ecosystem import get_infrastructure_engine
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem import GlobalInfrastructureEcosystemService
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.model.global_ecosystem.global_model_ecosystem import get_model_catalog, validate_resource_record
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.model import InfrastructureResource, InfrastructureCategory, InfrastructureResourceType


def test_infrastructure_model_package_exports_existing_resource_contract():
    assert InfrastructureResource
    assert InfrastructureCategory.SERVER.value == "server"
    assert InfrastructureResourceType.VPS.value == "vps"


def test_global_infrastructure_catalog_has_all_twenty_one_service_domains():
    service = GlobalInfrastructureEcosystemService()
    assert len(service.get_modules()) == 21
    assert service.get_overview()["provider_operations_enabled"] is False


def test_global_infrastructure_catalog_marks_provider_connections_unconfigured():
    catalog = GlobalInfrastructureEcosystemService().get_catalog()
    assert catalog["providers"]
    assert all(item["status"] in {"NOT_CONFIGURED", "CATALOG_ONLY"} for item in catalog["providers"])


def test_global_infrastructure_models_validate_minimum_resource_contract():
    valid = {"resource_id": "srv-001", "resource_type": "vps", "category": "compute"}
    assert validate_resource_record(valid) == []
    assert validate_resource_record({"resource_id": "", "resource_type": "vps"})


def test_core_owns_resource_contract_validation():
    result = GlobalInfrastructureCoreService().validate_resource({"resource_id": "srv-001", "resource_type": "vps", "category": "compute"})
    assert result["success"] is True
    assert result["validated_by"] == "GLOBAL_INFRASTRUCTURE_CORE"


def test_engine_owns_lifecycle_metadata_without_duplicating_core_validation():
    engine = get_infrastructure_engine()
    engine.start()
    try:
        status = engine.status()
        assert status["state"] == "RUNNING"
        assert status["layer"] == "ENGINE"
        assert status["provider_operations_enabled"] is False
        assert not hasattr(engine, "validate_resource")
    finally:
        engine.stop()


def test_model_catalog_is_exposed():
    assert "resource_identity" in get_model_catalog()


def test_global_infrastructure_engine_is_registered_by_bootstrap():
    from backend.core.bootstrap import Bootstrap
    bootstrap = Bootstrap()
    bootstrap.register_engines()
    engine = bootstrap.engine_manager.get_engine("global_infrastructure")
    assert engine is get_infrastructure_engine()
    assert engine.status()["layer"] == "ENGINE"


def test_global_infrastructure_manager_checks_required_structure_and_external_provider_ownership():
    from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.manager import get_manager
    health = get_manager().health()
    assert health["expected_domain_count"] == 21
    assert health["present_domain_count"] == 21
    assert health["healthy"] is True
    assert health["provider_operations_enabled"] is False
    assert health["expected_ecosystem_domain_count"] == 15
    assert health["present_ecosystem_domain_count"] == 15


def test_provider_adapters_are_registered_from_backend_global_ecosystem():
    from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.modules import ROOT_MODULES
    assert ROOT_MODULES["hostinger_api"] == "backend.global_ecosystem.global_hosting_ecosystem.hostinger_api"
    assert ROOT_MODULES["nsfwinfra"] == "backend.global_ecosystem.nsfwinfra_ecosystem.nsfwinfra"


def test_all_global_infrastructure_domain_packages_have_structural_managers():
    from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.manager import get_manager
    health = get_manager().health()
    assert health["expected_global_package_count"] == 21
    assert health["present_global_package_count"] == 21
    assert all(health["checks"][f"global_package_{name}"] for name in (
        "backup", "billing", "content_delivery_network", "containers", "database", "domain_name_system", "domains",
        "email", "firewall", "file_transfer_protocol", "hosting", "ip_address_management", "load_balancer", "model",
        "monitoring", "network", "object_storage", "security", "server", "transport_layer_security", "storage",
    ))
    assert health["healthy"] is True


def test_global_ios_ecosystem_matches_the_platform_contract_boundary():
    from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.ios import IOSInfrastructureManager, IOSResource
    from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.ios.global_ecosystem.global_ios_ecosystem import get_manager
    resource = IOSResource(resource_id="ios-device-001", version="18")
    assert IOSInfrastructureManager.validate_resource(resource)["valid"] is True
    health = get_manager().health()
    assert health["healthy"] is True
    assert health["provider_operations_enabled"] is False
