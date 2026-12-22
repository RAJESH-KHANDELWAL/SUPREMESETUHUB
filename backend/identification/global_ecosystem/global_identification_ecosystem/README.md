# Global Identification Ecosystem

Purpose: backend-wide identification boundary for identifiers and generation workflows.

The canonical ID generator remains in `backend/identity/generator.py`. This package exposes a compatibility facade and does not create a second generator. Permanent User IDs use `USR-` followed by 16 uppercase hexadecimal characters.
