# BACKEND HARDWARE

Hardware-domain boundary for the SUPREMESETUHUB backend.

- `global_ecosystem/global_hardware_ecosystem/` owns hardware taxonomy and metadata validation.
- Hardware discovery, telemetry, firmware updates, device control and vendor APIs are out of scope for this offline catalog layer.
- No device probing or privileged system access occurs during import or health checks.
