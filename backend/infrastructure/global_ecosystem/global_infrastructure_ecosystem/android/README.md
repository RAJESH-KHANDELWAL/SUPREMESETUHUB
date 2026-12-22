# Infrastructure Android

The Android Infrastructure domain owns Android device/runtime metadata contracts, platform integration boundaries, and Android-specific infrastructure status.

## Components
- `controller.py`: Android infrastructure controller boundary.
- `model.py`: typed Android resource metadata, including API level.
- `service.py`: provider-neutral Android status contract.
- `manager.py`: Android resource validation, status aggregation, and health reporting.
- `global_ecosystem/global_android_ecosystem/`: public Global Android Infrastructure adapter.

Shared operating-system abstractions remain in the sibling OS domain. Device discovery, package installation, remote management, and provider operations remain disabled until explicitly implemented and configured.
