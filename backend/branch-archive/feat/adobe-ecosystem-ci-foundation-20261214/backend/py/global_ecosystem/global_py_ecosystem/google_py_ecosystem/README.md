# Google Python Ecosystem

Python-language integration boundary for the Google ecosystem.

- Uses official Google Python client libraries only when explicitly installed by the host application.
- Keeps credentials and client construction outside this package.
- Does not make network calls during import, health checks, or catalog inspection.
- Reports SDK availability separately from live Google API connectivity.

The package is an adapter boundary, not a claim that every Google API is enabled or connected.
