# ORACLE CLOUD INFRASTRUCTURE HOSTING API ECOSYSTEM

- Package: `global_oracle_cloud_infrastructure_hosting_api_ecosystem`
- API parent: `backend/api/global_ecosystem/global_api_ecosystem/global_hosting_api_ecosystem/`
- Matching Core package: `backend/core/global_ecosystem/global_core_ecosystem/global_hosting_core_ecosystem/global_oracle_cloud_infrastructure_hosting_core_ecosystem/`
- Scope: provider-specific API integration boundary and metadata.
- Current state: catalog scaffold only; no live API connection is claimed.

## Implementation requirements
1. Verify the provider's official API documentation and supported operations.
2. Define authentication scopes and store credentials only through an approved external secret manager.
3. Add typed request/response schemas, validation, rate-limit handling and audit logging.
4. Add mocked tests before enabling any live provider calls.
5. Keep provisioning, billing, DNS changes and destructive actions disabled until separately authorized.
