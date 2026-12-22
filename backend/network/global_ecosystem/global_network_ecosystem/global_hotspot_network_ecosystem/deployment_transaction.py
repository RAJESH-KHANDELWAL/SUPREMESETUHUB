"""Transactional config writes with in-memory and persistent crash recovery.

This module never changes routes, firewall state, kernel settings, or services.
"""
from __future__ import annotations

import base64
from dataclasses import dataclass, field
import json
import os
from pathlib import Path
import tempfile
import uuid

from .runtime_adapter import HotspotDeploymentPlan

_ALLOWED_FILES = {"hostapd.conf", "dnsmasq.conf", "global_hotspot.nft"}
_JOURNAL_VERSION = 1


@dataclass
class DeploymentReceipt:
    """Rollback record; journal_path is present when durable recovery is enabled."""
    status: str
    target_dir: Path
    originals: dict[str, bytes | None] = field(default_factory=dict)
    original_modes: dict[str, int | None] = field(default_factory=dict)
    written_files: tuple[str, ...] = ()
    journal_path: Path | None = None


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
        if hasattr(os, "O_DIRECTORY"):
            dir_fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(dir_fd)
            finally:
                os.close(dir_fd)
    finally:
        try:
            temp_path.unlink()
        except FileNotFoundError:
            pass


def _journal_payload(directory: Path, originals: dict[str, bytes | None],
                     modes: dict[str, int | None], names: tuple[str, ...],
                     status: str) -> dict:
    return {
        "version": _JOURNAL_VERSION,
        "status": status,
        "target_dir": str(directory),
        "written_files": list(names),
        "originals": {
            name: None if originals[name] is None else base64.b64encode(originals[name]).decode("ascii")
            for name in names
        },
        "original_modes": modes,
    }


def _save_journal(path: Path, payload: dict) -> None:
    encoded = (json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
    _atomic_write(path, encoded, 0o600)


def _restore(directory: Path, originals: dict[str, bytes | None],
             modes: dict[str, int | None], names: tuple[str, ...]) -> None:
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError("rollback target directory is no longer a real directory")
    for name in names:
        if name not in _ALLOWED_FILES:
            raise ValueError("rollback record contains an unapproved filename")
        destination = directory / name
        if destination.is_symlink():
            raise ValueError(f"refusing to follow symlink during rollback: {name}")
        if destination.exists() and not destination.is_file():
            raise ValueError(f"rollback destination is not a regular file: {name}")
    for name in reversed(names):
        destination = directory / name
        previous = originals[name]
        if previous is None:
            destination.unlink(missing_ok=True)
        else:
            _atomic_write(destination, previous, modes[name] if modes[name] is not None else 0o600)


def write_config_transaction(
    plan: HotspotDeploymentPlan,
    target_dir: str | os.PathLike[str],
    *,
    confirm: bool = False,
    dry_run: bool = True,
    journal_dir: str | os.PathLike[str] | None = None,
) -> DeploymentReceipt:
    """Write allowlisted files; dry-run is default.

    Pass an existing, private journal_dir to enable crash recovery. Real writes
    require both confirm=True and dry_run=False.
    """
    if not isinstance(plan, HotspotDeploymentPlan) or not plan.sensitive:
        raise ValueError("a sensitive Global Hotspot deployment plan is required")
    names_set = set(plan.files)
    if not names_set or not names_set.issubset(_ALLOWED_FILES):
        raise ValueError("deployment plan contains an unapproved filename")
    names = tuple(sorted(names_set))
    if dry_run:
        return DeploymentReceipt("dry_run", Path(target_dir))
    if confirm is not True:
        raise PermissionError("explicit confirmation is required to write configuration")

    directory = Path(target_dir)
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError("target_dir must be an existing, real directory")
    directory = directory.resolve()

    journal_path = None
    if journal_dir is not None:
        journal_root = Path(journal_dir)
        if journal_root.is_symlink() or not journal_root.is_dir():
            raise ValueError("journal_dir must be an existing, real directory")
        journal_root = journal_root.resolve()
        if os.name == "posix" and journal_root.stat().st_mode & 0o077:
            raise PermissionError("journal_dir must not be accessible by group or others")

    originals: dict[str, bytes | None] = {}
    modes: dict[str, int | None] = {}
    for name in names:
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

    if journal_dir is not None:
        transaction_dir = journal_root / uuid.uuid4().hex
        transaction_dir.mkdir(mode=0o700)
        if os.name == "posix":
            os.chmod(transaction_dir, 0o700)
        journal_path = transaction_dir / "manifest.json"
        _save_journal(journal_path, _journal_payload(directory, originals, modes, names, "prepared"))

    written: list[str] = []
    try:
        for name in names:
            _atomic_write(directory / name, plan.files[name].encode("utf-8"), 0o600)
            written.append(name)
        if journal_path is not None:
            _save_journal(journal_path, _journal_payload(directory, originals, modes, names, "applied"))
    except Exception:
        _restore(directory, originals, modes, names)
        if journal_path is not None:
            _save_journal(journal_path, _journal_payload(directory, originals, modes, names, "rolled_back"))
        raise

    return DeploymentReceipt("applied", directory, originals, modes, names, journal_path)


def rollback_config_transaction(receipt: DeploymentReceipt) -> DeploymentReceipt:
    """Restore original contents/modes or remove files created by this transaction."""
    if not isinstance(receipt, DeploymentReceipt) or receipt.status != "applied":
        raise ValueError("only an applied transaction can be rolled back")
    _restore(receipt.target_dir, receipt.originals, receipt.original_modes, receipt.written_files)
    receipt.status = "rolled_back"
    if receipt.journal_path is not None:
        payload = json.loads(receipt.journal_path.read_text(encoding="utf-8"))
        payload["status"] = "rolled_back"
        _save_journal(receipt.journal_path, payload)
    return receipt


def recover_config_transaction(journal_path: str | os.PathLike[str]) -> str:
    """Recover a prepared/applied transaction after process exit using its journal."""
    path = Path(journal_path)
    if path.is_symlink() or not path.is_file():
        raise ValueError("journal_path must be a regular, non-symlink file")
    if os.name == "posix" and path.stat().st_mode & 0o077:
        raise PermissionError("journal file must not be accessible by group or others")
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload.get("version") != _JOURNAL_VERSION:
        raise ValueError("unsupported or invalid journal version")
    status = payload.get("status")
    if status == "rolled_back":
        return status
    if status not in {"prepared", "applied"}:
        raise ValueError("journal has an invalid transaction status")
    names_raw = payload.get("written_files")
    if not isinstance(names_raw, list) or not names_raw or any(
        not isinstance(name, str) or name not in _ALLOWED_FILES for name in names_raw
    ) or len(set(names_raw)) != len(names_raw):
        raise ValueError("journal contains invalid filenames")
    originals_raw = payload.get("originals")
    modes_raw = payload.get("original_modes")
    if not isinstance(originals_raw, dict) or set(originals_raw) != set(names_raw):
        raise ValueError("journal originals do not match written files")
    if not isinstance(modes_raw, dict) or set(modes_raw) != set(names_raw):
        raise ValueError("journal modes do not match written files")
    originals: dict[str, bytes | None] = {}
    modes: dict[str, int | None] = {}
    for name in names_raw:
        encoded = originals_raw[name]
        originals[name] = None if encoded is None else base64.b64decode(encoded, validate=True)
        mode = modes_raw[name]
        if mode is not None and (not isinstance(mode, int) or mode < 0 or mode > 0o777):
            raise ValueError("journal contains an invalid file mode")
        modes[name] = mode
    directory = Path(payload.get("target_dir", ""))
    if not directory.is_absolute():
        raise ValueError("journal target directory must be absolute")
    _restore(directory, originals, modes, tuple(names_raw))
    payload["status"] = "rolled_back"
    _save_journal(path, payload)
    return "rolled_back"
