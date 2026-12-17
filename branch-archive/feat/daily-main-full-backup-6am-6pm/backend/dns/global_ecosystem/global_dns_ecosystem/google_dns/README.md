# Google Cloud DNS Ecosystem

Provider adapter boundary for Google Cloud DNS managed zones and record sets.

## Scope
- Exposes Google Cloud DNS provider metadata.
- Lists records only through an explicitly injected client.
- Allows CREATE, UPDATE and DELETE only when the caller supplies explicit approval.
- Validates zone identifiers, record types, values and TTLs through the shared DNS contracts.

## Security and runtime boundary
- This package does not load credentials, create SDK clients, or make network calls.
- Construct a Google Cloud DNS client in the owning application using workload identity
  or a secret manager, then inject it into `GoogleDNSEcosystem`.
- Never commit service-account JSON, OAuth secrets, access tokens or private keys.
- An injected client is not proof of live connectivity; health remains unverified until
  an application-level provider check is performed.

## Example
```python
from backend.dns.global_ecosystem.global_dns_ecosystem.google_dns import GoogleDNSEcosystem

adapter = GoogleDNSEcosystem(client=application_managed_google_dns_client)
records = adapter.list_records("managed-zone-id")
```
