from backend.core.global_ecosystem.global_core_ecosystem.global_hotspot_core_ecosystem.catalog import get_catalog
from backend.core.global_ecosystem.global_core_ecosystem.global_hotspot_core_ecosystem.contracts import (
    HotspotConfig, HotspotConfigError, HotspotLifecycle, LifecycleState,
)
from backend.core.global_ecosystem.global_core_ecosystem.global_hotspot_core_ecosystem.manager import HotspotCoreEcosystemManager


def test_catalog_identity_and_capabilities():
    catalog = get_catalog()
    assert catalog["ecosystem_id"] == "core.global_hotspot"
    assert catalog["name"] == "Global Hotspot Core Ecosystem"
    assert catalog["live_integration_verified"] is False
    assert "lifecycle" in catalog["capabilities"]


def test_config_validation_accepts_wifi_and_lan_uplinks():
    config = HotspotConfig("SetuHub", "IN", "wlan0", uplink_interfaces=("eth0", "wwan0"))
    assert config.validate() is config


def test_config_validation_rejects_ap_as_uplink():
    config = HotspotConfig("SetuHub", "IN", "wlan0", uplink_interfaces=("wlan0",))
    try:
        config.validate()
    except HotspotConfigError:
        pass
    else:
        raise AssertionError("AP interface must not also be an uplink")


def test_lifecycle_rejects_invalid_transition():
    lifecycle = HotspotLifecycle()
    lifecycle.transition(LifecycleState.STARTING)
    lifecycle.transition(LifecycleState.RUNNING)
    try:
        lifecycle.transition(LifecycleState.STARTING)
    except ValueError:
        pass
    else:
        raise AssertionError("running -> starting must be rejected")


def test_manager_health_requires_running_and_passing_checks():
    manager = HotspotCoreEcosystemManager()
    manager.transition(LifecycleState.STARTING)
    manager.transition(LifecycleState.RUNNING)
    assert manager.health({"ap": True, "dhcp": True}).healthy
    assert not manager.health({"ap": True, "dhcp": False}).healthy
