# Google Workspace Core Ecosystem

Independent suite-level Core package for Google's productivity, communication, collaboration and administration products.

## Core responsibilities
- Canonical suite identity, product taxonomy, component relationships and evidence status.
- Capability metadata for administration, communication, scheduling, documents, file storage, learning, automation, marketplace and compliance.
- Policy boundaries and explicit separation between suite metadata and executable integrations.

## Package files
- `product_manifest.json` — suite identity and related product packages.
- `official_inventory.json` — Google-documented suite components, developer platforms and API product inventory.
- `capability_matrix.json` — product domains and capability ownership boundaries.
- `api_registry.json` — official API service identifiers and separately classified GA/Preview MCP endpoints.
- `security_and_authorization.json` — project enablement, OAuth, least-privilege and approval controls.
- `product_relationships.json` — references to independent component Core packages.
- `manager.py` / `manager.php` — metadata-only managers.
- `test_manager.py` — manager contract checks.

## Architecture rules
Workspace is a suite umbrella. Gmail, Drive, Docs, Sheets, Slides, Calendar, Meet, Chat, Forms and other constituent products retain their own Core packages. This package references those products; it must not duplicate their product-specific implementation.

## API and MCP distinction
REST APIs, Apps Script, add-ons, Chat apps, Marketplace interfaces and MCP servers are separate developer surfaces. MCP tool counts and endpoints are source-snapshot metadata, not guarantees of tenant access or permanent counts. Classroom and Universal Search MCP are marked Developer Preview in the cited source.

## Security boundary
Core managers read repository metadata only. They do not authenticate to a Workspace tenant, read email/files/calendar data, provision services or execute Google APIs. API enablement, OAuth scopes, user consent, administrator approval, quotas and edition eligibility must be checked by the relevant integration layer.

## Official sources
- https://developers.google.com/workspace/products
- https://developers.google.com/workspace/guides/enable-apis
- https://developers.google.com/workspace/guides/get-started
- https://developers.google.com/workspace/guides/configure-mcp-servers/
- https://developers.google.com/workspace/guides/mcp-server-tools?hl=en
- https://developers.google.com/workspace/support

Status: official suite and developer-product inventory recorded; capability and API/MCP reference matrices added. Per-method OAuth scope, quota, edition and live-tenant verification remain separate follow-up work.
