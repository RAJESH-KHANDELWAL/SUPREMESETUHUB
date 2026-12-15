# Google Official Catalog — DATABASE

This package defines the database-facing schema boundary for source-attributed Google product, Cloud product, and API Discovery records.

- Product sources: https://about.google/products/ and https://cloud.google.com/products
- Cloud documentation catalog: https://docs.cloud.google.com/docs/product-list
- API source: https://www.googleapis.com/discovery/v1/apis
- Records retain their source URL and verification status.
- Persistence requires an explicitly injected repository implementing `save_snapshot(snapshot)`.
- No database connection, Google OAuth flow, network synchronization, or provider access is performed by this package.
- This is a SUPREMESETUHUB integration boundary, not a Google-published database hierarchy.
