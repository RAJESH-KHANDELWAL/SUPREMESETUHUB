# AWS Official Source Audit

Snapshot date: 2026-12-01

## Current baseline

- Existing General Reference inventory: 269 named entries.
- Official AWS API Models tree snapshot: 452 service SDK-ID model folders and 452 JSON model files, captured from tree SHA `5f67801665323ce243c208079783ed895324e99a` on 2026-12-01.
- Existing API family groupings: 16.
- Existing Core architecture: 16 family packages and 13 domain packages, per the current Core status document.

## Important correction

The 269 General Reference entries are service endpoint/quota reference entries. They must not be presented as the complete AWS product catalogue or the complete set of AWS APIs. A service endpoint record, commercial product, documentation service, IAM service-reference namespace, SDK client, and CloudFormation resource type are different entities.

## Official source registry

See `aws_official_source_registry.json` for authoritative AWS sources and ingestion status.

## Official sources reviewed and identified

- [AWS Products directory](https://aws.amazon.com/products/) — commercial product/service directory; dynamically rendered and not yet fully ingested.
- [AWS Documentation Overview](https://aws.amazon.com/documentation-overview/) — 203 named entries captured across 25 categories; documentation entries, not an active product count.
- [AWS General Reference](https://docs.aws.amazon.com/general/latest/gr/aws-service-information.html) — 269 endpoint/quota entries captured; not product/API totals.
- [AWS Service Authorization Reference](https://docs.aws.amazon.com/service-authorization/latest/reference/service-reference.html) and its machine-readable [mapping](https://servicereference.us-east-1.amazonaws.com/v1/mapping.json) — service IAM actions, resources, condition keys and SDK operation-to-action mapping.
- [AWS API Models (Smithy)](https://github.com/aws/api-models-aws) — official public service API model repository, daily updates, technical interface definitions for public AWS APIs. The snapshot inventory now captures 452 SDK-ID folders/model files with per-file blob SHAs and a reproducible tree SHA; service names and operations still need model-level extraction.
- [CloudFormation resource types](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-template-resource-type-ref.html) and [resource specifications](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/cfn-resource-specification.html) — resource-type/property metadata; not commercial products.


## Required next implementation passes

1. Ingest the AWS Service Authorization Reference service list, mapping.json, and service-level action/resource/condition-key records.
2. Extract human-readable service names, model versions, API operations, protocols, auth traits, input/output shapes and error metadata from the 452 captured Smithy model files; validate the directory snapshot against the source tree.
3. Ingest CloudFormation resource specifications and preserve resource type IDs, property schemas, regional differences and deprecation markers separately from product records.
4. Reconcile AWS Products and Documentation Overview against General Reference, IAM service prefixes, Smithy SDK IDs and CloudFormation resource types; classify products, services, features, developer tools, endpoints, legacy and discontinued entries.
5. Generate canonical cross-source inventory with source-level evidence and statuses, then map to existing 16 Core/API family packages and 13 domain packages without duplicating package trees.
6. Generate product-level Python/PHP managers only for verified records; run source inventory, directory parity, Python import/contract tests and PHP syntax/contract tests. Keep catalog-only status until live integrations are independently implemented and verified.

## Safety boundary

Catalog managers are metadata only until a separately reviewed integration implements official API operations, authentication, signing, account authorization, and regional availability checks.
