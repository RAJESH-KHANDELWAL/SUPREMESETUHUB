# AWS Official Catalog Parity — staged implementation

Snapshot date: 2026-11-30

## Changes in this branch
- Preserves the existing 16 service-family packages.
- Adds individual Core and API packages for 265 additional General Reference entries.
- Each generated package has Python and PHP metadata manager entry points.
- Adds a separate official-source registry for AWS Products, Documentation Overview, General Reference, Service Authorization Reference, and CloudFormation resource specifications.
- Enriches the General Reference snapshot with explicit classification and per-entry Core/API package mapping.

## Scope and limitations
- 269 General Reference entries are not equivalent to 269 distinct commercial products.
- Products, documentation pages, endpoint/quota records, IAM service references, SDK models, and CloudFormation resource types are different source datasets. The registry records them separately; un-ingested sources are explicitly marked.
- Generated API managers are metadata-only placeholders. They do not claim an official API exists and do not make network requests.
- No credentials, signing, account access, provisioning, resource mutation, or live connectivity is implemented.

## Remaining official-source reconciliation
1. Ingest Service Authorization Reference service-list, per-service actions/resources/condition keys, and SDK mappings.
2. Ingest CloudFormation regional resource specifications and keep resource types separate from product/service identifiers.
3. Reconcile AWS Products and Documentation Overview against General Reference; classify products, services, features, tools, endpoints, and legacy entries separately.
4. Generate verified Core/API coverage and run Python tests plus PHP syntax checks.

## Official sources
- https://aws.amazon.com/products/
- https://aws.amazon.com/documentation-overview/
- https://docs.aws.amazon.com/general/latest/gr/aws-service-information.html
- https://docs.aws.amazon.com/service-authorization/latest/reference/service-reference.html
- https://servicereference.us-east-1.amazonaws.com/v1/service-list.json
- https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-template-resource-type-ref.html
- https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/cfn-resource-specification.html
