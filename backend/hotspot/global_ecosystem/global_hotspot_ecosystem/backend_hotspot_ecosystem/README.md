# Backend Hotspot Ecosystem

## Goal
Linux-based internet sharing hotspot supporting Ethernet/LAN and existing WiFi as uplinks, serving many client devices.

## Runtime architecture
- Uplink detection and priority: NetworkManager / nmcli.
- WiFi access point: hostapd or a dedicated WiFi 6 access point.
- DHCP and DNS: dnsmasq.
- Routing and NAT: iproute2 and nftables.
- Backend API: Python service; PostgreSQL for durable device/configuration/usage records.
- Dashboard: separate frontend consuming authenticated backend APIs.
- Observability: structured logs, health checks, connection and traffic metrics.

## Linux requirements
Supported Linux distribution with systemd; NetworkManager, hostapd, dnsmasq, iproute2, nftables, iw, Python 3.11+, PostgreSQL for production.
Two independent network interfaces are recommended: one uplink and one AP-capable WiFi interface. A single radio is acceptable only when its driver supports concurrent client/AP mode and compatible channel operation. For reliable multi-client use, prefer a dedicated WiFi 6 access point connected by Gigabit Ethernet.

## Safety boundary
The first manager is a read-only preflight tool. It does not alter routes, firewall rules, NetworkManager profiles, hostapd configuration, or system services. Network changes require an explicit deployment procedure, console access, and rollback plan.

## Scale
Many-device capacity depends on access-point model, radios, channel congestion, bandwidth, and concurrent traffic. Use multiple managed APs for larger deployments.
