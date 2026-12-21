"""Render validated Linux hotspot configuration without applying it.

This module never executes commands, writes files, changes routes, or starts services.
Callers must keep passphrases in a secret manager and protect rendered output.
"""
from __future__ import annotations

from dataclasses import dataclass
import ipaddress
import re

_INTERFACE = re.compile(r"^[A-Za-z0-9_-]{1,15}$")


class HotspotNetworkConfigError(ValueError):
    """Raised when hotspot runtime configuration is unsafe or inconsistent."""


@dataclass(frozen=True)
class HotspotNetworkConfig:
    ssid: str
    country_code: str
    ap_interface: str
    uplink_interface: str
    channel: int
    ap_address: str
    subnet: str
    dhcp_start: str
    dhcp_end: str
    dns_servers: tuple[str, ...] = ("1.1.1.1", "9.9.9.9")

    def validate(self) -> "HotspotNetworkConfig":
        if not isinstance(self.ssid, str) or not 1 <= len(self.ssid.encode("utf-8")) <= 32:
            raise HotspotNetworkConfigError("SSID must contain 1 to 32 UTF-8 bytes")
        if any(ord(c) < 32 or ord(c) == 127 for c in self.ssid):
            raise HotspotNetworkConfigError("SSID must not contain control characters")
        if not isinstance(self.country_code, str) or not re.fullmatch(r"[A-Z]{2}", self.country_code):
            raise HotspotNetworkConfigError("country_code must be two uppercase letters")
        for label, interface in (("AP", self.ap_interface), ("uplink", self.uplink_interface)):
            if not isinstance(interface, str) or not _INTERFACE.fullmatch(interface):
                raise HotspotNetworkConfigError(f"{label} interface name is invalid")
        if self.ap_interface == self.uplink_interface:
            raise HotspotNetworkConfigError("AP and uplink interfaces must be different")
        if not isinstance(self.channel, int) or isinstance(self.channel, bool) or not 1 <= self.channel <= 196:
            raise HotspotNetworkConfigError("channel must be an integer from 1 to 196")
        try:
            network = ipaddress.ip_network(self.subnet, strict=True)
            ap = ipaddress.ip_address(self.ap_address)
            start = ipaddress.ip_address(self.dhcp_start)
            end = ipaddress.ip_address(self.dhcp_end)
        except ValueError as exc:
            raise HotspotNetworkConfigError("AP address, subnet, or DHCP range is invalid") from exc
        if network.version != 4 or ap.version != 4 or start.version != 4 or end.version != 4:
            raise HotspotNetworkConfigError("hotspot subnet and addresses must use IPv4")
        if ap not in network or start not in network or end not in network:
            raise HotspotNetworkConfigError("AP and DHCP addresses must belong to the hotspot subnet")
        if start > end or ap in (start, end) or ap in range(int(start), int(end) + 1):
            raise HotspotNetworkConfigError("DHCP range must be ordered and must not include the AP address")
        if ap in (network.network_address, network.broadcast_address):
            raise HotspotNetworkConfigError("AP address cannot be the network or broadcast address")
        if not isinstance(self.dns_servers, tuple) or not self.dns_servers:
            raise HotspotNetworkConfigError("at least one DNS server is required")
        for server in self.dns_servers:
            try:
                ipaddress.ip_address(server)
            except ValueError as exc:
                raise HotspotNetworkConfigError("DNS server address is invalid") from exc
        return self


def render_hostapd(config: HotspotNetworkConfig, passphrase: str) -> str:
    """Render hostapd config; passphrase is supplied at runtime, never stored here."""
    config.validate()
    if not isinstance(passphrase, str) or not 8 <= len(passphrase.encode("utf-8")) <= 63:
        raise HotspotNetworkConfigError("WPA2 passphrase must contain 8 to 63 UTF-8 bytes")
    if any(ord(c) < 32 or ord(c) == 127 for c in passphrase):
        raise HotspotNetworkConfigError("WPA2 passphrase must not contain control characters")
    return "\\n".join((
        "country_code=" + config.country_code,
        "interface=" + config.ap_interface,
        "driver=nl80211",
        "ssid=" + config.ssid,
        "hw_mode=g",
        "channel=" + str(config.channel),
        "wmm_enabled=1",
        "auth_algs=1",
        "wpa=2",
        "wpa_key_mgmt=WPA-PSK",
        "rsn_pairwise=CCMP",
        "wpa_passphrase=" + passphrase,
        "",
    ))


def render_dnsmasq(config: HotspotNetworkConfig) -> str:
    """Render DHCP/DNS settings for the isolated AP interface."""
    config.validate()
    network = ipaddress.ip_network(config.subnet, strict=True)
    return "\\n".join((
        "interface=" + config.ap_interface,
        "bind-interfaces",
        "dhcp-authoritative",
        f"dhcp-range={config.dhcp_start},{config.dhcp_end},{network.netmask},12h",
        "dhcp-option=option:router," + config.ap_address,
        "dhcp-option=option:dns-server," + ",".join(config.dns_servers),
        "",
    ))


def render_nftables(config: HotspotNetworkConfig) -> str:
    """Render a dedicated NAT table; does not load rules into the host firewall."""
    config.validate()
    return "\\n".join((
        "table inet global_hotspot {",
        "  chain forward {",
        "    type filter hook forward priority filter; policy drop;",
        "    ct state established,related accept",
        f"    iifname \\"{config.ap_interface}\\" oifname \\"{config.uplink_interface}\\" accept",
        "  }",
        "  chain postrouting {",
        "    type nat hook postrouting priority srcnat; policy accept;",
        f"    oifname \\"{config.uplink_interface}\\" masquerade",
        "  }",
        "}",
        "",
    ))
