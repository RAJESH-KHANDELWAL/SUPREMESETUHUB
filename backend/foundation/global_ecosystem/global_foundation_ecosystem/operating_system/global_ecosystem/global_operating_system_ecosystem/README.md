# Global OS Ecosystem

## Responsibility
Own operating-system-neutral contracts and integrations shared across supported operating systems: OS detection, process/runtime abstractions, filesystem and environment interfaces, permissions, and platform capability contracts.

## Boundaries
- Keep platform-neutral OS abstractions here.
- Android-specific implementations remain in android.
- Do not treat this folder as Apple iOS-only; OS means operating systems generally.
- This document defines scope; it does not claim OS operations are implemented.
