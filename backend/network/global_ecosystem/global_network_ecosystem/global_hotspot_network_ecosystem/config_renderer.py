"""Render validated Linux hotspot configuration without applying it.

Rendering is side-effect-free. It never runs commands, writes files, changes
routes/firewall state, installs packages, or starts services.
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
        if any(ord(char) < 32 or ord(char) == 127 for char in self.ssid):
            raise HotspotNetworkConfigError("SSID must not contain control characters")
        if not isinstance(self.country_code, str) or not re.fullmatch(r"[A-Z]{2}", self.country_code):
            raise HotspotNetworkConfigError("country_code must be two uppercase letters")

        for label, interface in (("AP", self.ap_interface), ("uplink", self.uplink_interface)):
            if not isinstance(interface, str) or not _INTERFACE.fullmatch(interface):
                raise HotspotNetworkConfigError(f"{label} interface name is invalid")
        if self.ap_interface == self.uplink_interface:
            raise HotspotNetworkConfigError("AP and uplink interfaces must be different")

        # This renderer currently emits 2.4 GHz (hw_mode=g) configuration.
        if not isinstance(self.channel, int) or isinstance(self.channel, bool) or not 1 <= self.channel <= 13:
            raise HotspotNetworkConfigError("2.4 GHz channel must be an integer from 1 to 13")

        try:
            network = ipaddress.ip_network(self.subnet, strict=True)
            ap = ipaddress.ip_address(self.ap_address)
            start = ipaddress.ip_address(self.dhcp_start)
            end = ipaddress.ip_address(self.dhcp_end)
        except ValueError as exc:
            raise HotspotNetworkConfigError("AP address, subnet, or DHCP range is invalid") from exc

        if any(address.version != 4 for address in (ap, start, end)) or network.version != 4:
            raise HotspotNetworkConfigError("hotspot subnet and addresses must use IPv4")
        if network.num_addresses < 4:
            raise HotspotNetworkConfigError("hotspot subnet must provide usable host addresses")
        if any(address not in network for address in (ap, start, end)):
            raise HotspotNetworkConfigError("AP and DHCP addresses must belong to the hotspot subnet")
        reserved = {network.network_address, network.broadcast_address}
        if ap in reserved or start in reserved or end in reserved:
            raise HotspotNetworkConfigError("AP and DHCP addresses must be usable host addresses")
        if int(start) > int(end) or int(start) <= int(ap) <= int(end):
            raise HotspotNetworkConfigError("DHCP range must be ordered and must not include the AP address")

        if not isinstance(self.dns_servers, tuple) or not self.dns_servers:
            raise HotspotNetworkConfigError("at least one DNS server is required")
        for server in self.dns_servers:
            try:
                parsed = ipaddress.ip_address(server)
            except (ValueError, TypeError) as exc:
                raise HotspotNetworkConfigError("DNS server address is invalid") from exc
            if parsed.version != 4:
                raise HotspotNetworkConfigError("DNS servers must use IPv4")
        return self


def render_hostapd(config: HotspotNetworkConfig, passphrase: str) -> str:
    """Render hostapd config; supply credentials at runtime, never from source control."""
    config.validate()
    if not isinstance(passphrase, str) or not 8 <= len(passphrase) <= 63:
        raise HotspotNetworkConfigError("WPA2 passphrase must contain 8 to 63 ASCII characters")
    if any(ord(char) < 32 or ord(char) > 126 for char in passphrase):
        raise HotspotNetworkConfigError("WPA2 passphrase must contain printable ASCII only")
    return "\\n".join((
        "country_code=" + config.country_code,
        "ieee80211d=1",
        "interface=" + config.ap_interface,
        "driver=nl80211",
        "ssid=" + config.ssid,
        "hw_mode=g",
        "channel=" + str(config.channel),
        "ieee80211n=1",
        "wmm_enabled=1",
        "auth_algs=1",
        "wpa=2",
        "wpa_key_mgmt=WPA-PSK",
        "rsn_pairwise=CCMP",
        "wpa_passphrase=" + passphrase,
        "",
    ))


def render_dnsmasq(config: HotspotNetworkConfig) -> str:
    """Render DHCP/DNS settings bound only to the AP interface."""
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
    """Render scoped AP forwarding/NAT rules without changing host firewall state."""
    config.validate()
    return "\\n".join((
        "table inet global_hotspot {",
        "  chain forward {",
        "    type filter hook forward priority filter; policy accept;",
        "    ct state established,related accept",
        f'    iifname "{config.ap_interface}" oifname "{config.uplink_interface}" accept',
        f'    iifname "{config.ap_interface}" drop',
        "  }",
        "  chain postrouting {",
        "    type nat hook postrouting priority srcnat; policy accept;",
        f'    ip saddr {config.subnet} oifname "{config.uplink_interface}" masquerade',
        "  }",
        "}",
        "",
    ))
