from backend.network.global_ecosystem.global_network_ecosystem.global_hotspot_network_ecosystem.config_renderer import (
    HotspotNetworkConfig, HotspotNetworkConfigError, render_dnsmasq, render_hostapd, render_nftables,
)


def config():
    return HotspotNetworkConfig(
        ssid="SetuHub", country_code="IN", ap_interface="wlan0", uplink_interface="eth0",
        channel=6, ap_address="10.42.0.1", subnet="10.42.0.0/24",
        dhcp_start="10.42.0.20", dhcp_end="10.42.0.200",
    )


def test_validates_and_renders_hostapd_without_committing_secret():
    rendered = render_hostapd(config(), "test-passphrase-123")
    assert "interface=wlan0" in rendered
    assert "ssid=SetuHub" in rendered
    assert "wpa_passphrase=test-passphrase-123" in rendered


def test_renders_dhcp_and_nat_for_separate_interfaces():
    dnsmasq = render_dnsmasq(config())
    nftables = render_nftables(config())
    assert "dhcp-range=10.42.0.20,10.42.0.200" in dnsmasq
    assert 'iifname "wlan0" oifname "eth0" accept' in nftables
    assert 'oifname "eth0" masquerade' in nftables


def test_rejects_same_ap_and_uplink_interface():
    invalid = HotspotNetworkConfig(
        ssid="SetuHub", country_code="IN", ap_interface="wlan0", uplink_interface="wlan0",
        channel=6, ap_address="10.42.0.1", subnet="10.42.0.0/24",
        dhcp_start="10.42.0.20", dhcp_end="10.42.0.200",
    )
    try:
        invalid.validate()
    except HotspotNetworkConfigError:
        pass
    else:
        raise AssertionError("AP and uplink interfaces must be distinct")


def test_rejects_dhcp_pool_containing_ap_address():
    invalid = HotspotNetworkConfig(
        ssid="SetuHub", country_code="IN", ap_interface="wlan0", uplink_interface="eth0",
        channel=6, ap_address="10.42.0.1", subnet="10.42.0.0/24",
        dhcp_start="10.42.0.1", dhcp_end="10.42.0.200",
    )
    try:
        invalid.validate()
    except HotspotNetworkConfigError:
        pass
    else:
        raise AssertionError("DHCP pool must not include AP address")


def test_rejects_invalid_passphrase():
    try:
        render_hostapd(config(), "short")
    except HotspotNetworkConfigError:
        pass
    else:
        raise AssertionError("short WPA2 passphrase must be rejected")


def test_renderers_return_multiline_config_text():
    hostapd = render_hostapd(config(), "test-passphrase-123")
    dnsmasq = render_dnsmasq(config())
    nftables = render_nftables(config())
    assert "\n" in hostapd
    assert "\n" in dnsmasq
    assert "\n" in nftables
    assert "table inet global_hotspot {" in nftables


def test_nftables_does_not_set_a_global_forward_drop_policy():
    rendered = render_nftables(config())
    assert "policy drop" not in rendered
    assert 'iifname "wlan0" drop' in rendered
    assert 'ip saddr 10.42.0.0/24 oifname "eth0" masquerade' in rendered


def test_rejects_newline_in_ssid():
    invalid = HotspotNetworkConfig(
        ssid="SetuHub" + chr(10) + "malicious=1", country_code="IN", ap_interface="wlan0", uplink_interface="eth0",
        channel=6, ap_address="10.42.0.1", subnet="10.42.0.0/24",
        dhcp_start="10.42.0.20", dhcp_end="10.42.0.200",
    )
    try:
        invalid.validate()
    except HotspotNetworkConfigError:
        pass
    else:
        raise AssertionError("SSID must reject newline configuration injection")
