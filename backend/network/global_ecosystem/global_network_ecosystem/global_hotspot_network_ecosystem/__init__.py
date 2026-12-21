"""Global Hotspot network configuration and runtime adapter contracts."""

from .config_renderer import (
    HotspotNetworkConfig, HotspotNetworkConfigError,
    render_dnsmasq, render_hostapd, render_nftables,
)
from .runtime_adapter import (
    HotspotDeploymentPlan, LinuxHotspotAdapter, RuntimeCapabilityReport,
    UnsupportedPlatformError, get_runtime_adapter, inspect_runtime,
)

__all__ = [
    "HotspotNetworkConfig", "HotspotNetworkConfigError", "HotspotDeploymentPlan",
    "LinuxHotspotAdapter", "RuntimeCapabilityReport", "UnsupportedPlatformError",
    "get_runtime_adapter", "inspect_runtime", "render_dnsmasq", "render_hostapd",
    "render_nftables",
]
