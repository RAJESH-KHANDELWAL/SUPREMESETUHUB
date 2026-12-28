"""Check the selected domain or all domains during full test collection."""
from importlib import import_module
import os

DOMAINS = (
    "android", "backup", "rebackup", "recovery", "rerecovery", "redatabase",
    "history", "rehistory", "storage", "restorage", "sync", "resync",
)


def test_infrastructure_domain_health():
    selected = os.environ.get("INFRASTRUCTURE_TEST_DOMAIN")
    domains = DOMAINS if selected is None else (selected,)
    for domain in domains:
        assert domain in DOMAINS, domain
        module = import_module(
            "backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem."
            f"{domain}.global_ecosystem.global_{domain}_ecosystem.manager"
        )
        report = module.get_manager().health()
        assert report["ecosystem_id"] == f"global-{domain}-ecosystem"
        assert report["healthy"] is True, report
        assert report["status"] == "READY", report
        assert report["provider_operations_enabled"] is False, report
