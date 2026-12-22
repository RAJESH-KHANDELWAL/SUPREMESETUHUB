# Repository Infrastructure

Repository-wide infrastructure contracts and orchestration live here. This layer owns shared interfaces and cross-layer coordination; it does not replace backend provider adapters or frontend presentation infrastructure.

- Foundation contract: `../foundation/architecture_contract.json`
- Backend execution and provider adapters: `../backend/infrastructure/`
- Frontend infrastructure adapters: `../frontend/infrastructure/`
- Provider mutations remain disabled unless an explicitly authorized backend service enables them.
