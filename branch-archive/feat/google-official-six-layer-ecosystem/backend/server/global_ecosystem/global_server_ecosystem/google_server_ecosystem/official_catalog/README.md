# GOOGLE SERVER — READ-ONLY CATALOG SERVICE CONTRACT

SERVER exposes status, health, snapshot listing and snapshot retrieval through a transport-neutral service facade. The host application supplies HTTP/RPC transport, authentication and authorization. This package does not claim that Google Cloud Run, Compute Engine, an HTTP server or a production endpoint has been deployed.

Enforce tenant isolation, request validation, rate limits, audit logs, output filtering and least privilege at the host/gateway. The service is read-only and never returns credential material or mutates catalog data.
