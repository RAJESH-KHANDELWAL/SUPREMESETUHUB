# Global OS Ecosystem

## Responsibility
Own operating-system-neutral contracts and integrations shared across supported operating systems: OS detection, process/runtime abstractions, filesystem and environment interfaces, permissions, and platform capability contracts.

## Boundaries
- Keep platform-neutral OS abstractions here.
- Android- and other platform-specific implementations remain in their respective platform folders.
- Do not treat this folder as Apple iOS-only; OS means operating systems generally.
- This folder defines scope; it does not claim that OS operations are implemented.
