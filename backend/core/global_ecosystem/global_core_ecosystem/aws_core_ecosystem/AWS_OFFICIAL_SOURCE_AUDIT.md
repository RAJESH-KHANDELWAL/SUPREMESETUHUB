# AWS Official Source Audit

Snapshot date: 2026-11-30

## Current baseline

- Existing General Reference inventory: 269 named entries.
- Existing API family groupings: 16.
- Existing Core architecture: 16 family packages and 13 domain packages, per the current Core status document.

## Important correction

The 269 General Reference entries are service endpoint/quota reference entries. They must not be presented as the complete AWS product catalogue or the complete set of AWS APIs. A service endpoint record, commercial product, documentation service, IAM service-reference namespace, SDK client, and CloudFormation resource type are different entities.

## Official source registry

See `aws_official_source_registry.json` for authoritative AWS sources and ingestion status.

## Required next implementation passes

1. Download and ingest the AWS Service Authorization Reference service list, individual action/resource/condition-key documents, and SDK mappings.
2. Ingest current CloudFormation resource specifications and preserve regional resource-type identifiers separately.
3. Reconcile AWS Products and Documentation Overview against General Reference, classifying products, services, features, developer tools, endpoints, legacy and discontinued entries.
4. Generate one canonical service inventory and produce matching Core/API package manifests. Existing family packages must be mapped and reused rather than duplicated.
5. Generate Python/PHP managers from the verified manifests, run path parity tests, Python tests and PHP syntax checks.

## Safety boundary

Catalog managers are metadata only until a separately reviewed integration implements official API operations, authentication, signing, account authorization, and regional availability checks.
