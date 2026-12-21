# Global Hotspot Core Ecosystem

**Canonical path:** `backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem/`

## Purpose
Owns domain contracts, configuration validation, lifecycle state transitions, health evaluation, capability registry, and orchestration boundaries for the Global Hotspot system. It is located inside **Global Core Ecosystem**, alongside the Global WiFi Core Ecosystem.

## Implemented core contracts
- Python `contracts.py`: immutable hotspot configuration, validation, lifecycle state machine, and health report model.
- Python `manager.py`: catalog access, capability checks, configuration validation, lifecycle transitions, and health evaluation.
- PHP `manager.php`: equivalent configuration validation and lifecycle transition contract.
- Python and PHP tests cover valid dual-uplink configuration (WiFi/LAN), invalid AP/uplink overlap, and lifecycle transition rules.

## Runtime boundary
These modules validate configuration and track declared state only. They do **not** configure Linux interfaces, start an access point, assign DHCP leases, modify DNS, NAT, firewall rules, or inspect client devices. Those actions require separately reviewed Linux adapters, explicit authorization, and integration tests on the target host.

## Security rules
- Manage only networks and devices the operator owns or is authorized to administer.
- Never commit passwords, tokens, private keys, or other credentials.
- Validate configuration before any privileged operation.
- Never silently overwrite existing host network or firewall configuration.

## Status
Core contracts and side-effect-free orchestration baseline implemented. Live Linux hotspot operation, hardware integration, and production deployment remain unverified.
