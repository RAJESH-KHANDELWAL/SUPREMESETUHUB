# Google Official Catalog — DATABASE

A source-attributed catalog boundary for Google product and API discovery records.

- Source references are retained with each normalized record.
- Persistence is opt-in and requires an injected repository implementing `save_snapshot(snapshot)`.
- This package does not open database connections, perform network synchronization, or claim live Google connectivity.
- Verification status defaults to `SOURCE_ATTRIBUTED_NOT_LIVE_VERIFIED`.
- This is a SUPREMESETUHUB integration contract, not a Google-published database hierarchy.
