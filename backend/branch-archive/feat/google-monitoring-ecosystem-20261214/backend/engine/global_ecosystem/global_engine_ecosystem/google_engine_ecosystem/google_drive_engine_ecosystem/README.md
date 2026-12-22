# Google Drive — ENGINE ecosystem

Product: **Google Drive**

## Technical mapping

**Evidence status:** `OFFICIAL_TECHNICAL_EVIDENCE_FOUND`.

The repository maps the following documented Drive API v3 operations to its injectable ENGINE adapter contract:

- Files: list, get, create, update, delete, copy, export, download, watch
- Permissions: list, create, update, delete

Official Google technical sources:
- https://developers.google.com/workspace/drive/api/reference/rest/v3
- https://developers.google.com/workspace/drive/api/reference/rest/v3/files
- https://developers.google.com/workspace/drive/api/guides/create-file

## Execution boundary

This mapping is **not** a claim that a Google Drive API client is implemented or connected. The current local `ProviderEngine` accepts an injected handler; no handler is configured by default. OAuth authorization, scopes, API enablement, credentials, quotas, and live request/response validation remain separate work.

The repository's CORE/API/ENGINE/SERVER/STORAGE/DATABASE taxonomy is a SUPREMESETUHUB engineering view, not a Google-published taxonomy.

Files: `catalog_scope.json`, `engine.py`, `manager.py`, `manager.php`, `test_manager.py`, `test.py`.
