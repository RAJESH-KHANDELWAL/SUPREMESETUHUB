# GLOBAL HARDWARE ECOSYSTEM

Hardware taxonomy and metadata contract for physical computing infrastructure.

Initial categories: processors, accelerators, memory, storage devices, motherboards, networking, power and cooling, firmware, peripherals, embedded systems and complete systems.

Provider-specific hardware catalogs belong in named subpackages. `google_hardware_ecosystem/` contains the Google hardware family metadata adapter.

The managers are offline-first: they validate supplied metadata only. They do not scan the host, read hardware identifiers, load drivers, change firmware, or claim that hardware is present.
