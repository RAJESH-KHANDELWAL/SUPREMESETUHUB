# Global Android Ecosystem

## Responsibility
Own Android-platform integration only: Android app/runtime compatibility, platform capability adapters, Android-specific configuration, and release compatibility.

## Boundaries
- Keep Android-specific code and contracts here.
- Shared platform-neutral contracts belong in the parent OS/Foundation layers.
- Do not store general backend services, provider credentials, backups, or shared OS abstractions here.
- This document defines scope; it does not claim Android operations are implemented.
