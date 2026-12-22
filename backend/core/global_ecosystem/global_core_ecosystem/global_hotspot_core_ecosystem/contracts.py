"""Validated, side-effect-free domain contracts for hotspot core."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class HotspotConfigError(ValueError):
    """Raised when a hotspot configuration is incomplete or unsafe."""


@dataclass(frozen=True)
class HotspotConfig:
    ssid: str
    country_code: str
    wireless_interface: str
    security: str = "wpa2-wpa3"
    uplink_interfaces: tuple[str, ...] = ()
    max_clients: int = 64

    def validate(self) -> "HotspotConfig":
        if not isinstance(self.ssid, str) or not 1 <= len(self.ssid.encode("utf-8")) <= 32:
            raise HotspotConfigError("SSID must contain 1 to 32 UTF-8 bytes")
        if any(ord(char) < 32 or ord(char) == 127 for char in self.ssid):
            raise HotspotConfigError("SSID must not contain control characters")
        if not self.country_code or len(self.country_code) != 2 or not self.country_code.isalpha() or not self.country_code.isupper():
            raise HotspotConfigError("country_code must be a two-letter uppercase ISO code")
        if not self.wireless_interface or not self.wireless_interface.replace("-", "").replace("_", "").isalnum():
            raise HotspotConfigError("wireless_interface must be a valid interface identifier")
        if self.security not in {"wpa2", "wpa2-wpa3", "wpa3"}:
            raise HotspotConfigError("security must be wpa2, wpa2-wpa3, or wpa3")
        if not isinstance(self.max_clients, int) or isinstance(self.max_clients, bool) or not 1 <= self.max_clients <= 4096:
            raise HotspotConfigError("max_clients must be an integer from 1 to 4096")
        if self.wireless_interface in self.uplink_interfaces:
            raise HotspotConfigError("wireless AP interface cannot also be an uplink")
        if len(set(self.uplink_interfaces)) != len(self.uplink_interfaces):
            raise HotspotConfigError("uplink_interfaces must not contain duplicates")
        for interface in self.uplink_interfaces:
            if not interface or not interface.replace("-", "").replace("_", "").isalnum():
                raise HotspotConfigError("each uplink must be a valid interface identifier")
        return self


class LifecycleState(str, Enum):
    STOPPED = "stopped"
    STARTING = "starting"
    RUNNING = "running"
    STOPPING = "stopping"
    FAILED = "failed"


_ALLOWED_TRANSITIONS = {
    LifecycleState.STOPPED: {LifecycleState.STARTING},
    LifecycleState.STARTING: {LifecycleState.RUNNING, LifecycleState.FAILED, LifecycleState.STOPPING},
    LifecycleState.RUNNING: {LifecycleState.STOPPING, LifecycleState.FAILED},
    LifecycleState.STOPPING: {LifecycleState.STOPPED, LifecycleState.FAILED},
    LifecycleState.FAILED: {LifecycleState.STOPPING, LifecycleState.STOPPED},
}


@dataclass
class HotspotLifecycle:
    state: LifecycleState = LifecycleState.STOPPED

    def transition(self, target: LifecycleState) -> LifecycleState:
        if not isinstance(target, LifecycleState):
            raise ValueError("target must be a LifecycleState")
        if target not in _ALLOWED_TRANSITIONS[self.state]:
            raise ValueError(f"invalid hotspot lifecycle transition: {self.state.value} -> {target.value}")
        self.state = target
        return self.state


@dataclass(frozen=True)
class HealthReport:
    healthy: bool
    state: LifecycleState
    checks: dict[str, bool]
    detail: Optional[str] = None
