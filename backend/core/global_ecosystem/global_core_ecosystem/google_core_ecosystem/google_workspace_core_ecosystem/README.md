# Google Workspace Core Ecosystem

Independent Core package for the Google Workspace productivity and collaboration suite.

## Scope
- Suite-level product identity, taxonomy, component relationships, lifecycle and evidence status.
- Links to separately maintained Core packages for Gmail, Drive, Docs, Sheets, Slides, Calendar, Meet, Chat, Forms and Admin SDK.
- Suite-level capability mapping must be grounded in official Google Workspace documentation.

## Package files
- `product_manifest.json`: suite identity, related product packages and verification boundaries.
- `manager.py` / `manager.php`: read-only metadata managers.
- `catalog_scope.json`: official-source and mapping status.

## Boundary
This package does not replace the independent product packages listed in the manifest. It does not authenticate to a Workspace tenant, read customer data, provision services, or execute Google APIs. Core is a repository architecture label, not a Google-published product taxonomy.

## Evidence status
Official product home: https://workspace.google.com/ . Detailed component/API/edition mapping remains pending source-by-source verification.
