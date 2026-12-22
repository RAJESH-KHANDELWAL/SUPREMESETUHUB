# Google SERVER Ecosystem

## Responsibility
SERVER describes publicly documented hosting, server-side runtime, deployment, network-facing service and operations capabilities. It maps services such as virtual machines, managed Kubernetes, serverless application hosting, load balancing, DNS, networking and observability where official documentation supports the mapping.

SERVER is a **repository-defined technical view**, not a claim about Google's private server fleet or internal topology.

## Owns
- Hosting and deployment capability records
- VM, managed container, application and serverless hosting references
- Public networking, load balancing, DNS and edge delivery metadata
- Deployment lifecycle, service health and observability references
- Server/hosting applicability and source-backed product mappings

## Does not own
Product identity (CORE), public API schemas (API), compute/processing semantics (ENGINE), database semantics (DATABASE), data persistence lifecycle (STORAGE), or Cloud catalogue ownership/provisioning (CLOUD).

## Folder and file contract
Use `google_<product_slug>_server_ecosystem/` only for documented hosting/server behavior. Root components include `architecture/`, `deployment/`, `networking/`, `operations/`, `observability/`, `security/`, `services/`, `google_official_data/`, `manager.py`, `manager.php` and tests.

## Evidence examples
Compute Engine, Google Kubernetes Engine, Cloud Run, App Engine and VMware Engine have public hosting/compute documentation. Map only their documented functions; do not classify every Google app as a server product.

No private server count, data-center topology, live deployment or server provisioning is claimed.
