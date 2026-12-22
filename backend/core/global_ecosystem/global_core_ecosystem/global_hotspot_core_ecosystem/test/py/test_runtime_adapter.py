from types import SimpleNamespace

import pytest

from backend.network.global_ecosystem.global_network_ecosystem.global_hotspot_network_ecosystem.runtime_adapter import (
    LinuxHotspotAdapter, UnsupportedNativeAdapter, UnsupportedPlatformError, get_runtime_adapter,
)
from backend.network.global_ecosystem.global_network_ecosystem.global_hotspot_network_ecosystem.config_renderer import HotspotNetworkConfig


def sample_config():
    return HotspotNetworkConfig(
        ssid="SetuHub", country_code="IN", ap_interface="wlan0", uplink_interface="eth0",
        channel=6, ap_address="10.42.0.1", subnet="10.42.0.0/24",
        dhcp_start="10.42.0.20", dhcp_end="10.42.0.200",
    )


def test_selects_linux_provider():
    assert isinstance(get_runtime_adapter("Linux"), LinuxHotspotAdapter)


@pytest.mark.parametrize("name", ["Windows", "Darwin", "FreeBSD"])
def test_other_platforms_report_native_provider_unimplemented(name):
    adapter = get_runtime_adapter(name)
    assert isinstance(adapter, UnsupportedNativeAdapter)
    report = adapter.inspect()
    assert report.supported is False
    assert report.runtime_apply_enabled is False
    assert report.status == "native_provider_not_implemented"


def test_linux_probe_is_read_only_and_detects_ap_mode():
    calls = []

    def fake_run(args, **kwargs):
        calls.append((args, kwargs))
        return SimpleNamespace(
            returncode=0,
            stdout="Wiphy phy0\n\tSupported interface modes:\n\t\t* managed\n\t\t* AP\n\nBand 1:",
        )

    adapter = LinuxHotspotAdapter(
        system_name="Linux", which=lambda name: f"/usr/sbin/{name}", run=fake_run,
    )
    report = adapter.inspect()
    assert report.ap_mode_supported is True
    assert report.supported is True
    assert report.runtime_apply_enabled is False
    assert calls[0][0] == ["/usr/sbin/iw", "list"]
    assert calls[0][1]["shell"] is False


def test_linux_probe_reports_missing_tools_without_running_commands():
    calls = []
    adapter = LinuxHotspotAdapter(
        system_name="Linux",
        which=lambda name: None if name == "nft" else f"/usr/sbin/{name}",
        run=lambda *args, **kwargs: calls.append(args),
    )
    report = adapter.inspect()
    assert report.status == "missing_dependencies"
    assert report.missing_dependencies == ("nft",)
    assert calls == []


def test_linux_plan_is_render_only_and_marks_secret_as_sensitive():
    adapter = LinuxHotspotAdapter(system_name="Linux", which=lambda _: None, run=lambda *a, **k: None)
    plan = adapter.render_plan(sample_config(), "test-passphrase-123")
    assert set(plan.files) == {"hostapd.conf", "dnsmasq.conf", "global_hotspot.nft"}
    assert plan.requires_administrator is True
    assert plan.apply_enabled is False
    assert plan.sensitive is True
    assert "wpa_passphrase=test-passphrase-123" in plan.files["hostapd.conf"]


def test_non_linux_native_plan_fails_explicitly():
    with pytest.raises(UnsupportedPlatformError):
        get_runtime_adapter("Windows").render_plan(sample_config(), "test-passphrase-123")
