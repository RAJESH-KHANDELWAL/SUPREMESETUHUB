"""Portable, non-invasive runtime adapter selection for Global Hotspot."""
from __future__ import annotations

from dataclasses import dataclass
import platform
import re
import shutil
import subprocess
from typing import Callable

from .config_renderer import HotspotNetworkConfig, render_dnsmasq, render_hostapd, render_nftables


class UnsupportedPlatformError(RuntimeError):
    """Native hotspot provisioning is unavailable for the selected OS."""


@dataclass(frozen=True)
class RuntimeCapabilityReport:
    platform: str
    provider: str
    status: str
    supported: bool
    runtime_apply_enabled: bool = False
    missing_dependencies: tuple[str, ...] = ()
    ap_mode_supported: bool | None = None
    detail: str = ""


@dataclass(frozen=True)
class HotspotDeploymentPlan:
    platform: str
    provider: str
    files: dict[str, str]
    requires_administrator: bool
    apply_enabled: bool
    sensitive: bool
    warnings: tuple[str, ...]


class HotspotRuntimeAdapter:
    provider = "abstract"

    def inspect(self) -> RuntimeCapabilityReport:
        raise NotImplementedError

    def render_plan(self, config: HotspotNetworkConfig, passphrase: str) -> HotspotDeploymentPlan:
        raise NotImplementedError


class LinuxHotspotAdapter(HotspotRuntimeAdapter):
    """Read-only Linux prerequisite probe and in-memory configuration planner."""

    provider = "linux.hostapd_dnsmasq_nftables"
    REQUIRED_TOOLS = ("hostapd", "dnsmasq", "nft", "iw")

    def __init__(
        self, *, system_name: str | None = None,
        which: Callable[[str], str | None] = shutil.which,
        run: Callable[..., subprocess.CompletedProcess[str]] = subprocess.run,
    ) -> None:
        self._system_name = system_name or platform.system()
        self._which = which
        self._run = run

    def inspect(self) -> RuntimeCapabilityReport:
        if self._system_name != "Linux":
            return RuntimeCapabilityReport(
                self._system_name, self.provider, "wrong_platform", False,
                detail="Linux provider selected on a non-Linux operating system.",
            )
        paths = {tool: self._which(tool) for tool in self.REQUIRED_TOOLS}
        missing = tuple(tool for tool, path in paths.items() if not path)
        ap_mode: bool | None = None
        detail = "Read-only inspection; no host configuration or network state changed."
        iw_path = paths["iw"]
        if iw_path:
            try:
                result = self._run(
                    [iw_path, "list"], check=False, capture_output=True,
                    text=True, timeout=8, shell=False,
                )
                if result.returncode == 0:
                    match = re.search(
                        r"Supported interface modes:\s*(.*?)(?:\n\s*\n|\Z)",
                        result.stdout or "", flags=re.DOTALL,
                    )
                    modes = match.group(1) if match else ""
                    ap_mode = bool(re.search(r"^\s*\*\s*AP\s*$", modes, re.MULTILINE))
                    if not ap_mode:
                        detail = "Wireless driver did not report AP mode support."
                else:
                    detail = "Read-only 'iw list' capability probe failed."
            except (OSError, subprocess.TimeoutExpired):
                detail = "Read-only wireless capability probe could not complete."
        else:
            detail = "The iw utility is required to inspect Wi-Fi AP-mode capability."

        if missing:
            status = "missing_dependencies"
        elif ap_mode is False:
            status = "unsupported_hardware"
        elif ap_mode is None:
            status = "capability_unverified"
        else:
            status = "prerequisites_detected_manual_review_required"
        return RuntimeCapabilityReport(
            self._system_name, self.provider, status, not missing and ap_mode is True,
            missing_dependencies=missing, ap_mode_supported=ap_mode, detail=detail,
        )

    def render_plan(self, config: HotspotNetworkConfig, passphrase: str) -> HotspotDeploymentPlan:
        config.validate()
        return HotspotDeploymentPlan(
            "Linux", self.provider,
            {
                "hostapd.conf": render_hostapd(config, passphrase),
                "dnsmasq.conf": render_dnsmasq(config),
                "global_hotspot.nft": render_nftables(config),
            },
            requires_administrator=True, apply_enabled=False, sensitive=True,
            warnings=(
                "Plan only: no files are written and no commands are executed.",
                "Protect hostapd.conf because it contains the Wi-Fi passphrase.",
                "Review existing firewall, routes, regulatory domain, and adapter capabilities.",
                "This plan does not apply configuration; use the separate confirmed transaction and Linux service manager only after host-specific review.",
            ),
        )


class UnsupportedNativeAdapter(HotspotRuntimeAdapter):
    """Explicit unsupported provider for OSes without native integration."""

    def __init__(self, system_name: str) -> None:
        self.system_name = system_name
        self.provider = f"{system_name.lower()}.native_hotspot"

    def inspect(self) -> RuntimeCapabilityReport:
        return RuntimeCapabilityReport(
            self.system_name, self.provider, "native_provider_not_implemented", False,
            detail="Shared contracts run on this OS; native hotspot provisioning is not implemented.",
        )

    def render_plan(self, config: HotspotNetworkConfig, passphrase: str) -> HotspotDeploymentPlan:
        raise UnsupportedPlatformError(
            f"Native hotspot provisioning is not implemented for {self.system_name}"
        )


def get_runtime_adapter(system_name: str | None = None) -> HotspotRuntimeAdapter:
    detected = system_name or platform.system()
    if detected == "Linux":
        return LinuxHotspotAdapter(system_name=detected)
    return UnsupportedNativeAdapter(detected)


def inspect_runtime(system_name: str | None = None) -> RuntimeCapabilityReport:
    return get_runtime_adapter(system_name).inspect()
