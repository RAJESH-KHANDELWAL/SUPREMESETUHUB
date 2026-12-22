"""Explicit, reversible systemd service lifecycle for Linux Global Hotspot.

Dry-run is the default. This module never installs packages, enables services,
changes firewall rules, or modifies routes.
"""
from __future__ import annotations

from dataclasses import dataclass
import platform
import shutil
import subprocess
from typing import Callable, Sequence


_ALLOWED_SERVICES = ("hostapd", "dnsmasq")


class ServiceLifecycleError(RuntimeError):
    """Raised when a service operation is unsafe or cannot be completed."""


@dataclass(frozen=True)
class ServiceStateReport:
    platform: str
    manager: str
    available: bool
    states: dict[str, str]
    detail: str


@dataclass(frozen=True)
class ServiceTransactionResult:
    status: str
    desired_running: bool
    services: tuple[str, ...]
    previous_states: dict[str, bool]
    changed_services: tuple[str, ...]
    commands: tuple[tuple[str, ...], ...]
    rollback_performed: bool = False


class LinuxSystemdServiceManager:
    """Manage only hostapd/dnsmasq through fixed-argument systemctl calls."""

    def __init__(
        self,
        *,
        system_name: str | None = None,
        which: Callable[[str], str | None] = shutil.which,
        run: Callable[..., subprocess.CompletedProcess[str]] = subprocess.run,
    ) -> None:
        self._system_name = system_name or platform.system()
        self._which = which
        self._run = run

    def inspect(self, services: Sequence[str] = _ALLOWED_SERVICES) -> ServiceStateReport:
        names = _validate_services(services)
        if self._system_name != "Linux":
            return ServiceStateReport(self._system_name, "systemd", False, {},
                                      "Native systemd lifecycle is Linux-only.")
        systemctl = self._which("systemctl")
        if not systemctl:
            return ServiceStateReport(self._system_name, "systemd", False, {},
                                      "systemctl was not found; no service commands were run.")
        states: dict[str, str] = {}
        for name in names:
            try:
                result = self._run(
                    [systemctl, "is-active", "--quiet", f"{name}.service"],
                    check=False, capture_output=True, text=True, timeout=10, shell=False,
                )
            except (OSError, subprocess.TimeoutExpired):
                states[name] = "unknown"
                continue
            states[name] = "active" if result.returncode == 0 else (
                "inactive" if result.returncode == 3 else "unknown"
            )
        return ServiceStateReport(self._system_name, "systemd", True, states,
                                  "Read-only status inspection; no service state changed.")

    def apply(
        self,
        desired_running: bool,
        services: Sequence[str] = _ALLOWED_SERVICES,
        *,
        confirm: bool = False,
        dry_run: bool = True,
    ) -> ServiceTransactionResult:
        names = _validate_services(services)
        if not isinstance(desired_running, bool):
            raise ServiceLifecycleError("desired_running must be boolean")
        if self._system_name != "Linux":
            raise ServiceLifecycleError("native systemd lifecycle is supported only on Linux")
        systemctl = self._which("systemctl")
        if not systemctl:
            raise ServiceLifecycleError("systemctl is unavailable")
        if dry_run:
            commands = tuple((systemctl, "start" if desired_running else "stop",
                              f"{name}.service") for name in _ordered(names, desired_running))
            return ServiceTransactionResult("dry_run", desired_running, names, {}, (), commands)
        if confirm is not True:
            raise PermissionError("explicit confirmation is required for service changes")

        report = self.inspect(names)
        if any(state == "unknown" for state in report.states.values()):
            raise ServiceLifecycleError("service state is unknown; refusing a non-reversible change")
        previous = {name: report.states[name] == "active" for name in names}
        target = {name: desired_running for name in names}
        pending = [name for name in _ordered(names, desired_running) if previous[name] != target[name]]
        changed: list[str] = []
        commands: list[tuple[str, ...]] = []
        verb = "start" if desired_running else "stop"
        try:
            for name in pending:
                command = (systemctl, verb, f"{name}.service")
                commands.append(command)
                try:
                    result = self._run(list(command), check=False, capture_output=True,
                                       text=True, timeout=30, shell=False)
                except (OSError, subprocess.TimeoutExpired) as command_error:
                    # A lost response or timeout does not prove systemctl left
                    # the unit untouched. Inspect and compensate conservatively.
                    post_state = self.inspect((name,)).states.get(name, "unknown")
                    if post_state == "unknown" or (post_state == "active") != previous[name]:
                        changed.append(name)
                    raise ServiceLifecycleError(
                        f"systemctl {verb} did not return reliably for {name}.service"
                    ) from command_error
                if result.returncode != 0:
                    # A failed command can still have changed unit state. Probe
                    # before deciding whether compensation is required.
                    post_state = self.inspect((name,)).states.get(name, "unknown")
                    if post_state == "unknown" or (post_state == "active") != previous[name]:
                        # Unknown state is not proof that the failed command
                        # left the service untouched. Compensate to the known
                        # pre-transaction state and verify that restoration.
                        changed.append(name)
                    raise ServiceLifecycleError(
                        f"systemctl {verb} failed for {name}.service (exit {result.returncode})"
                    )
                changed.append(name)
                # Verify actual unit state; a successful systemctl exit alone
                # is not enough to claim the requested state was reached.
                verified_state = self.inspect((name,)).states.get(name, "unknown")
                if verified_state == "unknown" or (verified_state == "active") != desired_running:
                    raise ServiceLifecycleError(
                        f"service state verification failed for {name}.service"
                    )
        except Exception as operation_error:
            rollback_errors: list[str] = []
            for name in reversed(changed):
                restore_verb = "start" if previous[name] else "stop"
                command = (systemctl, restore_verb, f"{name}.service")
                commands.append(command)
                try:
                    result = self._run(list(command), check=False, capture_output=True,
                                       text=True, timeout=30, shell=False)
                    if result.returncode != 0:
                        rollback_errors.append(name)
                        continue
                    restored_state = self.inspect((name,)).states.get(name, "unknown")
                    if restored_state == "unknown" or (restored_state == "active") != previous[name]:
                        rollback_errors.append(name)
                except (OSError, subprocess.TimeoutExpired, ServiceLifecycleError):
                    rollback_errors.append(name)
            if rollback_errors:
                raise ServiceLifecycleError(
                    f"{operation_error}; rollback failed for: {', '.join(rollback_errors)}"
                ) from operation_error
            raise
        return ServiceTransactionResult("applied", desired_running, names, previous,
                                        tuple(changed), tuple(commands), False)


def _validate_services(services: Sequence[str]) -> tuple[str, ...]:
    if isinstance(services, (str, bytes)):
        raise ServiceLifecycleError("services must be a sequence of service names")
    names = tuple(services)
    if not names or len(names) != len(set(names)) or any(
        not isinstance(name, str) or name not in _ALLOWED_SERVICES for name in names
    ):
        raise ServiceLifecycleError("only unique hostapd and dnsmasq services are allowed")
    return names


def _ordered(names: tuple[str, ...], desired_running: bool) -> tuple[str, ...]:
    order = ("hostapd", "dnsmasq") if desired_running else ("dnsmasq", "hostapd")
    return tuple(name for name in order if name in names)
