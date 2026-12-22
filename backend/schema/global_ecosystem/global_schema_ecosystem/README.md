# Global Schema Ecosystem

Purpose: backend-wide schema boundary for request, response, validation, and shared data contracts.

The canonical request schemas remain in `backend/schemas/`. This ecosystem package re-exports the canonical user request schemas. The user update contract intentionally excludes username and email because those identity attributes are immutable.
