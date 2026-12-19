# Global Identity Ecosystem

Purpose: backend-wide identity boundary for identity records, lifecycle, validation, and identity services.

The canonical implementation remains in `backend/identity/`. This ecosystem package re-exports the canonical generator, model, and service; it does not create a second identity database. Username and email are lifetime identity attributes and cannot be changed after account creation.
