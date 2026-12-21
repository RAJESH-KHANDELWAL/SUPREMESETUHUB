# Global Hotspot Network Ecosystem

**Canonical path:** `backend/network/global_ecosystem/global_network_ecosystem/global_hotspot_network_ecosystem/`

## Purpose
Provide a common, OS-aware runtime interface for Global Hotspot. Shared configuration contracts are portable; native provisioning is delegated to explicit platform providers and is never assumed to work merely because the code runs.

## Implemented
- Validates SSID, country code, interface names, channel, IPv4 subnet, AP address, DHCP pool, and DNS servers.
- Renders hostapd, dnsmasq, and dedicated nftables configuration text for Linux.
- Common adapter selector identifies Linux versus other operating systems.
- Linux adapter performs read-only prerequisite and Wi-Fi AP-mode inspection using fixed-argument `iw list`; it does not invoke a shell.
- Linux adapter creates an in-memory deployment plan only. It does not change routes/firewall state, install packages, start services, or request elevation.\n- A separate systemd service manager supports read-only status inspection and explicit, reversible start/stop of only `hostapd` and `dnsmasq`; dry-run is the default and failed multi-service starts roll back services started by that transaction.
- A separate config transaction utility supports dry-run by default, explicit confirmation, atomic writes of only three allowlisted files, restrictive POSIX permissions, and in-process rollback. Supplying an existing private journal directory adds a persistent recovery manifest that can restore original files after process interruption.
- Windows, macOS, and other OSes return an explicit `native_provider_not_implemented` report rather than a false success.
- CI runs shared Python/PHP contract checks on Ubuntu 22.04, Ubuntu 24.04, Windows, and macOS.

## Platform support boundary
- **Linux:** Ubuntu, Debian, and Raspberry Pi OS (64-bit) are intended targets for a future privileged provider. Current Linux implementation only inspects dependencies and AP-mode capability and renders a plan. It does not start a live hotspot.
- **Windows and macOS:** shared contracts and adapter-selection tests run on these platforms. Native hotspot provisioning is not implemented.
- **Other systems:** shared contracts remain usable; native provisioning requires a separately reviewed provider.
- A missing tool, unsupported driver, missing AP mode, or unknown capability must be reported explicitly.

## Not yet implemented / verified
- Privileged network apply/rollback adapter, nftables/firewall integration, and automated service recovery after host reboot. The current transaction utility only writes config files; without a journal directory, its rollback receipt is in-memory and does not survive process exit. With a private journal directory, `recover_config_transaction()` can restore files after process exit.
- Native Windows and macOS runtime providers.
- Windows ACL hardening, IP forwarding, route management, and firewall integration. The recovery journal is local-file based, requires a private directory, and does not protect against a privileged attacker or journal tampering.
- Hardware/regulatory-domain checks beyond the read-only AP-mode probe.
- DHCP lease/client monitoring, uplink health checks, failover execution, bandwidth accounting, and captive portal.
- End-to-end testing on physical devices across the listed operating systems and adapters.

## Security
Only manage hosts and networks owned by the operator or explicitly authorized. Never commit credentials. Treat the in-memory hostapd plan and rollback receipt as sensitive because they can contain the Wi-Fi passphrase and previous configuration. The config writer and service manager default to dry-run; actual writes/service changes require explicit confirmation. Service lifecycle commands require Linux systemd and appropriate host privileges. POSIX files are written with mode 0600. On Windows, native ACL hardening is not yet implemented. Keep rollback receipts and journal manifests private; they contain previous configuration and may contain credentials. Review generated nftables rules against the host's existing firewall. Never run privileged Wi-Fi/network setup commands on generic GitHub-hosted CI runners.
