# Bada Business API — Links

This package exposes the canonical Bada Business link catalogue through the
internal CORE manager. It does not call a Bada Business remote API.

- `manager.py`: Python API facade; delegates catalogue reads to CORE.
- `manager.php`: PHP API metadata and verification-state facade.
- `__init__.py`: package exports.

The official provider API remains **NOT_VERIFIED**. Do not add remote
endpoints, authentication, scopes, or live integrations without an official
provider specification. Catalogue access is read-only.
