# Infrastructure OS

The OS Infrastructure domain owns operating-system resource metadata, host inventory contracts, runtime descriptors, and neutral lifecycle integration boundaries.

## Components
- `controller.py`: status and controller boundary.
- `model.py`: typed OS resource metadata.
- `service.py`: provider-neutral OS status contract.
- `manager.py`: validation, status aggregation, and health reporting.
- `global_ecosystem/global_os_ecosystem/`: public Global OS Infrastructure adapter.

Android-specific runtime and device metadata belong to the sibling Android domain. Host probing, remote command execution, and provider operations remain disabled until explicitly implemented and configured.
