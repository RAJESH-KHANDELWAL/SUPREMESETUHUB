# AWS product/service package generation — 2026-12-01

## Official sources used
- AWS Documentation Overview: 203 named documentation entries across 25 categories. These are documentation-listed entries, not a verified active commercial-product count.
- AWS General Reference: 269 service endpoints-and-quotas entries. These are not a commercial-product count or a complete SDK operation count.
- AWS services by category: https://docs.aws.amazon.com/whitepapers/latest/aws-overview/amazon-web-services-cloud-platform.html

## Individual package structure
- Core source entries: 203; each has its own `aws_<entry>_core_ecosystem/` directory with `manager.py` and `manager.php`.
- API service-reference entries: 269; each has its own `aws_<entry>_api_ecosystem/` directory with `manager.py` and `manager.php`.
- Existing packages were preserved. Where an exact individual package already existed, it was reused rather than duplicated.
- Managers resolve their canonical metadata from the official source inventory; they are metadata-only, with no live AWS calls or credential claims.

## Scope boundary
Documentation entries, General Reference endpoints/quota entries, commercial products, IAM service prefixes, SDK clients/operations, and CloudFormation resource types are distinct record types. The generated package count must not be described as a unique active product count. Further source reconciliation is still required.
