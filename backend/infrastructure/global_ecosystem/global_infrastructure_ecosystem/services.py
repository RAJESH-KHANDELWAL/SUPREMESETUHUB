"""Canonical ownership map for infrastructure domains migrated into this ecosystem."""
from .schemas import CatalogRecord

_BASE = "backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem"

SERVICES = (
    CatalogRecord("backup", "Backup", "domain_service", f"Canonical module: {_BASE}.backup."),
    CatalogRecord("billing", "Billing", "domain_service", f"Canonical module: {_BASE}.billing."),
    CatalogRecord("content_delivery_network", "Content Delivery Network", "domain_service", f"Canonical module: {_BASE}.content_delivery_network."),
    CatalogRecord("containers", "Containers", "domain_service", f"Canonical module: {_BASE}.containers."),
    CatalogRecord("database", "Database", "domain_service", f"Infrastructure adapters: {_BASE}.database; persistence remains backend.database."),
    CatalogRecord("domain_name_system", "Domain Name System", "domain_service", f"Canonical module: {_BASE}.domain_name_system."),
    CatalogRecord("domains", "Domains", "domain_service", f"Canonical module: {_BASE}.domains."),
    CatalogRecord("email", "Email", "domain_service", f"Canonical module: {_BASE}.email."),
    CatalogRecord("firewall", "Firewall", "domain_service", f"Canonical module: {_BASE}.firewall."),
    CatalogRecord("file_transfer_protocol", "File Transfer Protocol", "domain_service", f"Canonical module: {_BASE}.file_transfer_protocol."),
    CatalogRecord("hosting", "Hosting", "domain_service", f"Canonical module: {_BASE}.hosting."),
    CatalogRecord("ip_address_management", "IP Address Management", "domain_service", f"Canonical module: {_BASE}.ip_address_management."),
    CatalogRecord("load_balancer", "Load Balancer", "domain_service", f"Canonical module: {_BASE}.load_balancer."),
    CatalogRecord("model", "Infrastructure Models", "domain_service", f"Canonical module: {_BASE}.model."),
    CatalogRecord("monitoring", "Monitoring", "domain_service", f"Canonical module: {_BASE}.monitoring."),
    CatalogRecord("network", "Network", "domain_service", f"Canonical module: {_BASE}.network."),
    CatalogRecord("object_storage", "Object Storage", "domain_service", f"Canonical module: {_BASE}.object_storage."),
    CatalogRecord("security", "Security", "domain_service", f"Canonical module: {_BASE}.security."),
    CatalogRecord("server", "Server", "domain_service", f"Inventory module: {_BASE}.server; canonical server ecosystem: backend.server."),
    CatalogRecord("transport_layer_security", "Transport Layer Security", "domain_service", f"Canonical module: {_BASE}.transport_layer_security."),
    CatalogRecord("storage", "Storage", "domain_service", f"Inventory module: {_BASE}.storage; storage implementation remains backend.storage."),
    CatalogRecord("hostinger", "Hostinger Integration", "provider_adapter", "Existing adapters: backend.global_ecosystem.global_hosting_ecosystem.hostinger_api."),
    CatalogRecord("nsfwinfra", "NSFW Infrastructure", "domain_service", "Existing module: backend.global_ecosystem.nsfwinfra_ecosystem.nsfwinfra; subject to dedicated safety and policy governance."),
)
