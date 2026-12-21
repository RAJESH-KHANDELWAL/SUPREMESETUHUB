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
These modules validate configuration and describe service intent only. They do **not** install packages, execute privileged commands, configure Linux interfaces, start an access point, assign DHCP leases, modify DNS, NAT, firewall rules, or inspect client devices. Live adapters require a separately reviewed execution layer, explicit authorization, and integration tests on the target Linux host.

## Security rules
- Manage only networks and devices the operator owns or is authorized to administer.
- Never commit passwords, tokens, private keys, or other credentials.
- Validate configuration before any privileged operation.
- Never silently overwrite existing host network or firewall configuration.
- Do not execute shell strings; any future command runner must use fixed executable paths and argument arrays, with privilege and input validation.

## Status
Core contracts, declarative Linux service inventory, uplink policy validation, and side-effect-free orchestration baseline implemented. Live Linux hotspot operation, hardware integration, and production deployment remain unverified.
