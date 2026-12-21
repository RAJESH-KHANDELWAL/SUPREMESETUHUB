"""Global Hotspot network configuration and runtime adapter contracts."""

from .config_renderer import (
    HotspotNetworkConfig, HotspotNetworkConfigError,
    render_dnsmasq, render_hostapd, render_nftables,
)
from .deployment_transaction import (
    DeploymentReceipt, recover_config_transaction, rollback_config_transaction, write_config_transaction,
)
from .runtime_adapter import (
    HotspotDeploymentPlan, LinuxHotspotAdapter, RuntimeCapabilityReport,
    UnsupportedPlatformError, get_runtime_adapter, inspect_runtime,
)

__all__ = [
    "HotspotNetworkConfig", "HotspotNetworkConfigError", "HotspotDeploymentPlan",
    "LinuxHotspotAdapter", "RuntimeCapabilityReport", "UnsupportedPlatformError",
    "DeploymentReceipt", "recover_config_transaction", "get_runtime_adapter", "inspect_runtime",
    "rollback_config_transaction", "write_config_transaction",
    "render_dnsmasq", "render_hostapd", "render_nftables",
]
