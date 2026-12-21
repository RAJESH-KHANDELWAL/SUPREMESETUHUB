# Backend Global Hotspot Ecosystem

## Purpose
Linux-based internet-sharing hotspot backend. It accepts Ethernet/LAN and an existing WiFi connection as possible uplinks and is designed to serve multiple phones, laptops, tablets and other clients through a dedicated WiFi access point.

## Backend modules
- `manager.py`: read-only Linux dependency, interface and radio preflight.
- `config.py`: JSON/environment configuration loading and validation.
- `api.py`: loopback-only HTTP status, health and preflight endpoints.
- `service.py`: service entry point.
- `config.example.json`: safe starter configuration.

## Runtime architecture
- Uplink detection and priority: NetworkManager / nmcli.
- WiFi access point: hostapd or a dedicated WiFi 6 access point.
- DHCP and DNS: dnsmasq.
- Routing and NAT: iproute2 and nftables.
- Backend API: Python 3.11+ standard library; PostgreSQL can be added for durable device/configuration/usage records.
- Dashboard: separate frontend consuming authenticated backend APIs.
- Observability: structured logs, health checks, connection and traffic metrics.

## Start the status API
Copy `config.example.json` to `config.json`, then run:

```bash
python3 service.py --config config.json
```

Endpoints: `GET /health`, `GET /api/v1/hotspot/status`, `GET /api/v1/hotspot/preflight`.

The API binds to loopback only. POST/network-changing operations are deliberately disabled. Do not expose this service publicly.

## Linux requirements
Supported Linux distribution with systemd; NetworkManager, hostapd, dnsmasq, iproute2, nftables, iw, Python 3.11+. PostgreSQL is optional until persistent client/usage accounting is implemented.

Two independent network interfaces are recommended: one uplink and one AP-capable WiFi interface. A single radio is acceptable only when its driver supports concurrent client/AP mode and compatible channel operation. For reliable multi-client use, prefer a dedicated WiFi 6 access point connected by Gigabit Ethernet.

## Deployment boundary
This commit provides the backend service foundation and read-only diagnostics. It does not yet configure hostapd, DHCP, routes, NAT, firewall rules, NetworkManager profiles or system services. Enabling those operations requires explicit interface mapping, authentication/authorization, privilege separation, console access and a tested rollback plan.

## Scale
Many-device capacity depends on AP model, radios, channel congestion, bandwidth and concurrent traffic. Use multiple managed APs for larger deployments.
