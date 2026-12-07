# Google Calendar — ENGINE ecosystem

Product: **Google Calendar**

Official technical references:
- API overview: https://developers.google.com/workspace/calendar/api/guides/overview
- API reference: https://developers.google.com/workspace/calendar/api/v3/reference
- OAuth scopes: https://developers.google.com/workspace/calendar/api/auth

## ENGINE adapter

The injected adapter currently exposes a limited, offline-testable operation set:
- Calendar list and calendar metadata reads.
- Event list, get, create, update, patch and delete.
- Free/busy query.

The host must inject the API service and access-token provider. ENGINE does not create OAuth credentials, persist tokens, or claim a live Google connection. This adapter is not a complete implementation of every Calendar API resource or method.

The repository's CORE/API/ENGINE/SERVER/Storage/Database labels are a repository-defined technical view, not Google's published taxonomy.

Files: `catalog_scope.json`, `engine.py`, `manager.py`, `manager.php`, `test_manager.py`, `test_api_adapter.py`.
