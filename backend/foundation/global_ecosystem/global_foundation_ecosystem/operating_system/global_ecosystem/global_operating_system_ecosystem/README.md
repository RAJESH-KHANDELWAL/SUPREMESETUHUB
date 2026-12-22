# Global Operating System Ecosystem

## Responsibility
Own platform-neutral operating-system contracts shared across supported systems: process and runtime abstractions, filesystem and environment interfaces, permissions, and platform capabilities.

## Boundaries
- Keep platform-neutral OS abstractions here.
- Android-specific implementations remain in the Android ecosystem.
- Operating System is the full ecosystem name; do not shorten its canonical folder name to `os`.
- This contract layer does not claim that device-management or OS service operations are implemented.
