# Global Schema Ecosystem

Shared request validation lives in this package. Import account requests from
`user.py`, authentication requests from `auth.py`, business requests from
`business.py` and organization requests from `organization.py`.

Username and email are immutable, so the user update contract excludes them.
