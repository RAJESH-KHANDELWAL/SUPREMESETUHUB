from backend.core.global_ecosystem.global_core_ecosystem.global_hotspot_core_ecosystem.service_contracts import (
    LinuxService, ServiceContractError, Uplink, UplinkMode, UplinkPlan, get_service_definitions,
)


def test_linux_service_inventory_is_declarative():
    assert {item.service for item in get_service_definitions()} == set(LinuxService)
    assert all(item.required for item in get_service_definitions())


def test_failover_plan_accepts_wifi_and_lan_uplinks():
    plan = UplinkPlan(UplinkMode.FAILOVER, (Uplink("wlan1", 1), Uplink("eth0", 2)))
    assert plan.validate("wlan0") is plan


def test_uplink_plan_rejects_ap_interface_and_duplicate_priority():
    try:
        UplinkPlan(UplinkMode.FAILOVER, (Uplink("wlan0", 1),)).validate("wlan0")
    except ServiceContractError:
        pass
    else:
        raise AssertionError("AP interface must not be an uplink")
    try:
        UplinkPlan(UplinkMode.FAILOVER, (Uplink("wlan1", 1), Uplink("eth0", 1))).validate("wlan0")
    except ServiceContractError:
        pass
    else:
        raise AssertionError("failover priorities must be unique")


def test_uplink_plan_requires_an_enabled_uplink():
    plan = UplinkPlan(UplinkMode.BALANCED, (Uplink("eth0", 1, False),))
    try:
        plan.validate("wlan0")
    except ServiceContractError:
        pass
    else:
        raise AssertionError("at least one uplink must be enabled")
