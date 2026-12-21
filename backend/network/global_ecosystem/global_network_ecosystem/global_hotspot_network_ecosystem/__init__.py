"""Global Hotspot network configuration and runtime adapter contracts."""

from .config_renderer import (
    HotspotNetworkConfig,
    HotspotNetworkConfigError,
    render_dnsmasq,
    render_hostapd,
    render_nftables,
)
from .deployment_transaction import (
    DeploymentReceipt,
    recover_config_transaction,
    rollback_config_transaction,
    write_config_transaction,
)
from .runtime_adapter import (
    HotspotDeploymentPlan,
    LinuxHotspotAdapter,
    RuntimeCapabilityReport,
    UnsupportedPlatformError,
    get_runtime_adapter,
    inspect_runtime,
)
from .service_lifecycle import (
    LinuxSystemdServiceManager,
    ServiceLifecycleError,
    ServiceStateReport,
    ServiceTransactionResult,
)

__all__ = [
    "HotspotNetworkConfig",
    "HotspotNetworkConfigError",
    "HotspotDeploymentPlan",
    "LinuxHotspotAdapter",
    "LinuxSystemdServiceManager",
    "RuntimeCapabilityReport",
    "UnsupportedPlatformError",
    "ServiceLifecycleError",
    "ServiceStateReport",
    "ServiceTransactionResult",
    "DeploymentReceipt",
    "recover_config_transaction",
    "get_runtime_adapter",
    "inspect_runtime",
    "rollback_config_transaction",
    "write_config_transaction",
    "render_dnsmasq",
    "render_hostapd",
    "render_nftables",
]
