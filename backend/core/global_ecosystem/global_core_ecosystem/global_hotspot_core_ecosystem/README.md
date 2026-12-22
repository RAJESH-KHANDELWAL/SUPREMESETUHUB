# Global Hotspot Core Ecosystem

**Canonical path:** `backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem/`

## Purpose
Owns domain contracts, configuration validation, lifecycle state transitions, health evaluation, Linux service contracts, uplink policy validation, and orchestration boundaries for the Global Hotspot system. It is located inside **Global Core Ecosystem**, alongside the Global WiFi Core Ecosystem.

## Implemented core contracts
- Python `contracts.py`: immutable hotspot configuration, validation, lifecycle state machine, and health report model.
- Python `manager.py`: catalog access, capability checks, configuration validation, lifecycle transitions, and health evaluation.
- PHP `manager.php`: equivalent configuration validation and lifecycle transition contract.
- Python/PHP `service_contracts`: declarative inventory for hostapd, dnsmasq, nftables, and systemd.
- Uplink plan contracts: failover or balanced policy, unique interface validation, AP/uplink separation, and enabled-uplink checks.
- Python and PHP tests cover configuration, lifecycle, service inventory, and uplink plan validation.

## Runtime boundary
The core package owns portable domain contracts and does not itself perform privileged host operations. The separate Network package contains a Linux read-only capability probe, an in-memory configuration planner, an explicitly confirmed/dry-run-by-default config-file transaction, and a narrowly scoped systemd lifecycle manager for `hostapd` and `dnsmasq` with verification and compensation. These pieces are **not** a complete live hotspot deployment: they do not configure interfaces, IP forwarding, routes, DHCP/DNS runtime state, NAT, firewall policy, or client connectivity as one coordinated operation. See `backend/network/global_ecosystem/global_network_ecosystem/global_hotspot_network_ecosystem/README.md` for the exact boundary.

## Security rules
- Manage only networks and devices the operator owns or is authorized to administer.
- Never commit passwords, tokens, private keys, or other credentials.
- Validate configuration before any privileged operation.
- Never silently overwrite existing host network or firewall configuration.
- Do not execute shell strings; command runners must use fixed executable paths and argument arrays, with privilege and input validation.
- Keep config plans, rollback receipts, and persistent recovery journals private; they can contain Wi-Fi credentials or prior configuration.
- Never run privileged Wi-Fi/network setup commands on generic GitHub-hosted CI runners.

## Status
Core contracts, declarative service inventory, uplink policy validation, and side-effect-free orchestration baseline implemented. The Network package has limited Linux config-file and systemd lifecycle primitives, but full live hotspot deployment, hardware/client integration, Windows/macOS native providers, and production deployment remain unimplemented or unverified. CI configuration is not evidence of a passing run; verify the latest workflow results before release.
