# Google Official Catalog — SERVER

Read-only server service contract for serving source-attributed Google product and API catalog data.

- Official source references are Google Products, Google Cloud Products, Cloud Documentation Product List, Google API Discovery Directory, and Google for Developers.
- The package describes service operations and delegates to an explicitly injected catalog provider.
- It does not start an HTTP server, fetch remote data, configure credentials, or claim live Google connectivity.
- Provider-specific server families remain separate under this Google server ecosystem.
