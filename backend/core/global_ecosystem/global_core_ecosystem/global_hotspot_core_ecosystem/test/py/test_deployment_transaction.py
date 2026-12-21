import os

import pytest

from backend.network.global_ecosystem.global_network_ecosystem.global_hotspot_network_ecosystem.runtime_adapter import HotspotDeploymentPlan
from backend.network.global_ecosystem.global_network_ecosystem.global_hotspot_network_ecosystem.deployment_transaction import (
    rollback_config_transaction, write_config_transaction,
)


def plan(files=None):
    return HotspotDeploymentPlan(
        platform="Linux", provider="linux.hostapd_dnsmasq_nftables",
        files=files or {"hostapd.conf": "ssid=SetuHub\nwpa_passphrase=secret123\n",
                        "dnsmasq.conf": "interface=wlan0\n"},
        requires_administrator=True, apply_enabled=False, sensitive=True, warnings=(),
    )


def test_transaction_defaults_to_dry_run(tmp_path):
    receipt = write_config_transaction(plan(), tmp_path)
    assert receipt.status == "dry_run"
    assert list(tmp_path.iterdir()) == []


def test_write_requires_explicit_confirmation(tmp_path):
    with pytest.raises(PermissionError):
        write_config_transaction(plan(), tmp_path, dry_run=False)


def test_write_is_restricted_and_uses_private_permissions(tmp_path):
    receipt = write_config_transaction(plan(), tmp_path, confirm=True, dry_run=False)
    assert receipt.status == "applied"
    assert (tmp_path / "hostapd.conf").read_text().startswith("ssid=SetuHub")
    if os.name == "posix":
        assert (tmp_path / "hostapd.conf").stat().st_mode & 0o777 == 0o600
    assert set(receipt.written_files) == {"hostapd.conf", "dnsmasq.conf"}


def test_rollback_restores_existing_files_and_removes_new_files(tmp_path):
    (tmp_path / "hostapd.conf").write_text("old-secret-config")
    (tmp_path / "hostapd.conf").chmod(0o640)
    receipt = write_config_transaction(plan(), tmp_path, confirm=True, dry_run=False)
    rollback_config_transaction(receipt)
    assert receipt.status == "rolled_back"
    assert (tmp_path / "hostapd.conf").read_text() == "old-secret-config"
    if os.name == "posix":
        assert (tmp_path / "hostapd.conf").stat().st_mode & 0o777 == 0o640
    assert not (tmp_path / "dnsmasq.conf").exists()


def test_rejects_unapproved_filename_before_writing(tmp_path):
    with pytest.raises(ValueError, match="unapproved filename"):
        write_config_transaction(plan({"../../etc/passwd": "bad"}), tmp_path, confirm=True, dry_run=False)
    assert list(tmp_path.iterdir()) == []


@pytest.mark.skipif(os.name == "nt", reason="symlink creation may require Windows developer mode")
def test_rejects_symlink_destination(tmp_path):
    outside = tmp_path / "outside.txt"
    outside.write_text("untouched")
    (tmp_path / "hostapd.conf").symlink_to(outside)
    with pytest.raises(ValueError, match="symlink"):
        write_config_transaction(plan({"hostapd.conf": "ssid=SetuHub"}), tmp_path, confirm=True, dry_run=False)
    assert outside.read_text() == "untouched"


def test_rejects_non_sensitive_plan(tmp_path):
    unsafe = HotspotDeploymentPlan(
        platform="Linux", provider="test", files={"hostapd.conf": "x"},
        requires_administrator=False, apply_enabled=False, sensitive=False, warnings=(),
    )
    with pytest.raises(ValueError, match="sensitive"):
        write_config_transaction(unsafe, tmp_path, confirm=True, dry_run=False)


def test_rollback_can_only_run_once(tmp_path):
    receipt = write_config_transaction(plan(), tmp_path, confirm=True, dry_run=False)
    rollback_config_transaction(receipt)
    with pytest.raises(ValueError, match="only an applied"):
        rollback_config_transaction(receipt)
