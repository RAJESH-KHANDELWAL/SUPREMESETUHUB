# Google Product Ecosystems and Technical Layers

## Product-first model
Each Google product/service receives its own independent ecosystem directory (for example Gmail, Drive, Docs, Sheets, Maps, YouTube, Android, Search, Firebase and Google Cloud). Product folders own product-specific scope, official source evidence, APIs, capabilities, data models, lifecycle, security, operations, tests and integrations.

## Shared technical layers
The Google-wide architecture layers are CORE, API, ENGINE, SERVER, STORAGE, DATABASE and CLOUD. They are cross-cutting classifications. Product ecosystems link only to layers that are applicable and publicly evidenced. `unknown` is intentional and must not be silently converted into fact.

## Engine, Server and Cloud
- ENGINE remains a distinct layer for documented execution/processing contracts.
- SERVER remains a distinct layer for documented hosting, endpoints, networking and service delivery.
- CLOUD remains a distinct layer; Google Cloud is also its own product/platform ecosystem.
- Never claim knowledge of Google's private internal servers, databases, engines, topology or source code.

## Official discovery
Google's product directory groups offerings for all users, businesses and developers; it is not a single immutable product count and availability varies by country. Workspace product groupings include Gmail, Drive, Docs, Sheets, Meet, Calendar and other applications.

- https://about.google/products/
- https://workspace.google.com/intl/en_in/features/

## Rollout status
This update creates the shared layer packages and detailed Gmail and Drive product scaffolds. Other existing product directories still require the same product-first source audit in batches. Do not report all products as fully audited until complete.
