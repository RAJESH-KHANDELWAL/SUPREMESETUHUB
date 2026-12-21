# Backend Global Hotspot Ecosystem

This directory is the parent container for the Backend Global Hotspot Ecosystem.

## Structure

- `global_hotspot_core_ecosystem/` — central hotspot runtime foundation and service orchestration.
- CI, Workflow, Python Test, PHP Test, and GitHub Actions files remain in their separate repository-level and backend-level directory trees.

## Separation

This ecosystem remains separate from:
- Backend WiFi Ecosystem
- Backend Global WiFi Ecosystem

The `global_hotspot_core_ecosystem/` directory is the intended core child. No `backend_global_hotspot_ecosystem/` child directory is part of this structure.

## Implementation status

The core README documents the architecture and acceptance criteria. It does not claim that the Linux hotspot runtime service, network configuration, dashboard, or device-management implementation is complete.
