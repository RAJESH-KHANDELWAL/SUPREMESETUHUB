"""Declarative Linux service and uplink contracts; no commands are executed."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import re

_INTERFACE = re.compile(r"^[A-Za-z0-9_-]+$")


class ServiceContractError(ValueError):
    """Raised for an unsafe or inconsistent service plan."""


class LinuxService(str, Enum):
    HOSTAPD = "hostapd"
    DNSMASQ = "dnsmasq"
    NFTABLES = "nftables"
    SYSTEMD = "systemd"


@dataclass(frozen=True)
class ServiceDefinition:
    service: LinuxService
    package_name: str
    purpose: str
    required: bool = True


SERVICE_DEFINITIONS = (
    ServiceDefinition(LinuxService.HOSTAPD, "hostapd", "WiFi access-point management"),
    ServiceDefinition(LinuxService.DNSMASQ, "dnsmasq", "DHCP and DNS for hotspot clients"),
    ServiceDefinition(LinuxService.NFTABLES, "nftables", "Firewall and network address translation"),
    ServiceDefinition(LinuxService.SYSTEMD, "systemd", "Linux service lifecycle supervision"),
)


class UplinkMode(str, Enum):
    FAILOVER = "failover"
    BALANCED = "balanced"


@dataclass(frozen=True)
class Uplink:
    interface: str
    priority: int
    enabled: bool = True

    def validate(self) -> "Uplink":
        if not isinstance(self.interface, str) or not _INTERFACE.fullmatch(self.interface):
            raise ServiceContractError("uplink interface name is invalid")
        if not isinstance(self.priority, int) or isinstance(self.priority, bool) or self.priority < 1:
            raise ServiceContractError("uplink priority must be a positive integer")
        if not isinstance(self.enabled, bool):
            raise ServiceContractError("uplink enabled flag must be boolean")
        return self


@dataclass(frozen=True)
class UplinkPlan:
    mode: UplinkMode
    uplinks: tuple[Uplink, ...]

    def validate(self, ap_interface: str) -> "UplinkPlan":
        if not isinstance(self.mode, UplinkMode):
            raise ServiceContractError("mode must be a UplinkMode")
        if not self.uplinks:
            raise ServiceContractError("at least one uplink must be configured")
        for uplink in self.uplinks:
            uplink.validate()
            if uplink.interface == ap_interface:
                raise ServiceContractError("AP interface cannot be configured as an uplink")
        interfaces = [item.interface for item in self.uplinks]
        if len(interfaces) != len(set(interfaces)):
            raise ServiceContractError("uplink interfaces must be unique")
        priorities = [item.priority for item in self.uplinks]
        if self.mode == UplinkMode.FAILOVER and len(priorities) != len(set(priorities)):
            raise ServiceContractError("failover uplink priorities must be unique")
        if not any(item.enabled for item in self.uplinks):
            raise ServiceContractError("at least one uplink must be enabled")
        return self


def get_service_definitions() -> tuple[ServiceDefinition, ...]:
    """Return the immutable, declarative Linux service inventory."""
    return SERVICE_DEFINITIONS
