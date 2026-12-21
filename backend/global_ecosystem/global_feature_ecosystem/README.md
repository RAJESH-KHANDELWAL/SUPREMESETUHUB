# Backend Global Feature Ecosystem

Central backend registry for describing and resolving application features.

## Responsibilities
- Store feature metadata using a stable key, display name, and enabled state.
- Reject duplicate feature keys.
- Resolve feature availability through a small service API.

This is a foundation registry only. Provider-specific integrations and business implementations remain in their own ecosystems and should register here only after integration and tests.
