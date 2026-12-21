"""Transactional, config-file-only deployment with explicit rollback.

This module never changes routes, firewall state, kernel settings, or services.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import os
from pathlib import Path
import tempfile

from .runtime_adapter import HotspotDeploymentPlan

_ALLOWED_FILES = {"hostapd.conf", "dnsmasq.conf", "global_hotspot.nft"}


@dataclass
class DeploymentReceipt:
    """In-memory rollback record for one config-file transaction."""
    status: str
    target_dir: Path
    originals: dict[str, bytes | None] = field(default_factory=dict)
    original_modes: dict[str, int | None] = field(default_factory=dict)
    written_files: tuple[str, ...] = ()


def _atomic_write(path: Path, content: bytes, mode: int) -> None:
    fd, temp_name = tempfile.mkstemp(prefix=".global-hotspot-", dir=str(path.parent))
    temp_path = Path(temp_name)
    try:
        with os.fdopen(fd, "wb") as stream:
            if hasattr(os, "fchmod"):
                os.fchmod(stream.fileno(), mode)
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        if not hasattr(os, "fchmod"):
            os.chmod(temp_path, mode)
        os.replace(temp_path, path)
    finally:
        try:
            temp_path.unlink()
        except FileNotFoundError:
            pass


def write_config_transaction(
    plan: HotspotDeploymentPlan,
    target_dir: str | os.PathLike[str],
    *,
    confirm: bool = False,
    dry_run: bool = True,
) -> DeploymentReceipt:
    """Write allowlisted config files; dry-run is the default.

    The caller must explicitly set confirm=True and dry_run=False.
    The destination directory must already exist and must not be a symlink.
    """
    if not isinstance(plan, HotspotDeploymentPlan) or not plan.sensitive:
        raise ValueError("a sensitive Global Hotspot deployment plan is required")
    names = set(plan.files)
    if not names or not names.issubset(_ALLOWED_FILES):
        raise ValueError("deployment plan contains an unapproved filename")
    if dry_run:
        return DeploymentReceipt("dry_run", Path(target_dir))
    if confirm is not True:
        raise PermissionError("explicit confirmation is required to write configuration")

    directory = Path(target_dir)
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError("target_dir must be an existing, real directory")
    directory = directory.resolve()
    originals: dict[str, bytes | None] = {}
    modes: dict[str, int | None] = {}
    written: list[str] = []
    try:
        for name in sorted(names):
            destination = directory / name
            if destination.is_symlink():
                raise ValueError(f"refusing to replace symlink: {name}")
            if destination.exists() and not destination.is_file():
                raise ValueError(f"destination is not a regular file: {name}")
            if destination.exists():
                stat = destination.stat()
                originals[name] = destination.read_bytes()
                modes[name] = stat.st_mode & 0o777
            else:
                originals[name] = None
                modes[name] = None
            _atomic_write(destination, plan.files[name].encode("utf-8"), 0o600)
            written.append(name)
    except Exception:
        for name in reversed(written):
            destination = directory / name
            previous = originals[name]
            if previous is None:
                destination.unlink(missing_ok=True)
            else:
                _atomic_write(destination, previous, modes[name] or 0o600)
        raise
    return DeploymentReceipt("applied", directory, originals, modes, tuple(written))


def rollback_config_transaction(receipt: DeploymentReceipt) -> DeploymentReceipt:
    """Restore prior file contents or remove files created by this transaction."""
    if not isinstance(receipt, DeploymentReceipt) or receipt.status != "applied":
        raise ValueError("only an applied transaction can be rolled back")
    directory = receipt.target_dir
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError("rollback target directory is no longer a real directory")
    for name in receipt.written_files:
        if name not in _ALLOWED_FILES:
            raise ValueError("rollback receipt contains an unapproved filename")
        destination = directory / name
        if destination.is_symlink():
            raise ValueError(f"refusing to follow symlink during rollback: {name}")
    for name in reversed(receipt.written_files):
        destination = directory / name
        previous = receipt.originals[name]
        if previous is None:
            destination.unlink(missing_ok=True)
        else:
            _atomic_write(destination, previous, receipt.original_modes[name] or 0o600)
    receipt.status = "rolled_back"
    return receipt
