"""Public, read-only WebSetuHub service discovery catalog.

Inquiry-only until registrar, hosting, VPN, infrastructure, tax, billing,
provisioning, refund, and support integrations are configured and verified.
Explicit adult/pornographic hosting is not offered; any restricted-content
request requires legal and provider-policy review before acceptance.
"""
from fastapi import APIRouter

router = APIRouter(tags=["WebSetuHub Domain & Infrastructure"])

_SERVICES = [
    {
        "id": "domain-registration",
        "name": "Domain Registration & Renewal",
        "description": "Domain search, registration, renewal, transfer, DNS and ownership support.",
        "availability": "inquiry_only",
        "provider_connection": "not_configured",
        "live_availability_check": False,
        "checkout_enabled": False,
    },
    {
        "id": "shared-hosting",
        "name": "Shared Web Hosting",
        "description": "Entry-level website hosting for personal sites, creators and small businesses.",
        "availability": "inquiry_only",
        "provider_connection": "not_configured",
        "live_availability_check": False,
        "checkout_enabled": False,
    },
    {
        "id": "wordpress-hosting",
        "name": "Managed WordPress Hosting",
        "description": "WordPress installation, migration, updates, backups and support.",
        "availability": "inquiry_only",
        "provider_connection": "not_configured",
        "live_availability_check": False,
        "checkout_enabled": False,
    },
    {
        "id": "cloud-hosting",
        "name": "Cloud Web Hosting",
        "description": "Scalable cloud hosting options for growing websites and applications.",
        "availability": "inquiry_only",
        "provider_connection": "not_configured",
        "live_availability_check": False,
        "checkout_enabled": False,
    },
    {
        "id": "vps-cloud",
        "name": "Managed & Unmanaged VPS",
        "description": "Virtual private servers, operating-system setup and deployment assistance.",
        "availability": "inquiry_only",
        "provider_connection": "not_configured",
        "live_availability_check": False,
        "checkout_enabled": False,
    },
    {
        "id": "dedicated-server",
        "name": "Dedicated Server",
        "description": "Dedicated compute, storage, networking and server administration options.",
        "availability": "inquiry_only",
        "provider_connection": "not_configured",
        "live_availability_check": False,
        "checkout_enabled": False,
    },
    {
        "id": "vpn",
        "name": "VPN & Private Network Setup",
        "description": "Authorized VPN setup, private networking and configuration support.",
        "availability": "inquiry_only",
        "provider_connection": "not_configured",
        "live_availability_check": False,
        "checkout_enabled": False,
    },
    {
        "id": "dns-ssl-cdn",
        "name": "DNS, SSL/TLS & CDN",
        "description": "DNS records, DNSSEC, HTTPS certificates, CDN and edge-delivery setup.",
        "availability": "inquiry_only",
        "provider_connection": "not_configured",
        "live_availability_check": False,
        "checkout_enabled": False,
    },
    {
        "id": "server-management",
        "name": "Server Management & Security",
        "description": "Authorized server hardening, monitoring, patching and deployment support.",
        "availability": "inquiry_only",
        "provider_connection": "not_configured",
        "live_availability_check": False,
        "checkout_enabled": False,
    },
    {
        "id": "backup-migration",
        "name": "Backup, Restore & Migration",
        "description": "Website and server migration, scheduled backups and restore assistance.",
        "availability": "inquiry_only",
        "provider_connection": "not_configured",
        "live_availability_check": False,
        "checkout_enabled": False,
    },
    {
        "id": "restricted-content-review",
        "name": "Restricted-Content Hosting Eligibility Review",
        "description": "Pre-acceptance legal and provider-policy review for sensitive or age-restricted content. This is not an approval or hosting offer.",
        "availability": "review_required_not_for_sale",
        "provider_connection": "not_configured",
        "live_availability_check": False,
        "checkout_enabled": False,
        "acceptance_requires": [
            "jurisdiction-specific legal review",
            "written hosting-provider permission",
            "documented content ownership and consent",
            "effective age/access controls where legally required",
            "abuse reporting and prompt takedown procedures",
            "strict prohibition of child sexual abuse material, non-consensual intimate imagery, trafficking and other unlawful content",
        ],
    },
]


@router.get("/api/v1/domain-hosting/public/catalog")
def public_domain_hosting_catalog():
    """Return public service categories without private account/provider data."""
    return {
        "success": True,
        "catalog": "WEBSETUHUB_DOMAIN_HOSTING_AND_INFRASTRUCTURE",
        "catalog_version": "1.1.0",
        "mode": "inquiry_only",
        "plan_tiers": ["Normal", "Standard", "Professional", "Business", "Supreme"],
        "currency": None,
        "services": [dict(service) for service in _SERVICES],
        "notice": (
            "No live domain availability, provider pricing, checkout, payment, "
            "registration, VPN activation, server provisioning or hosting provisioning "
            "is enabled by this catalog. Plan names are tiers, not published offers. "
            "Restricted-content requests are not accepted unless separately cleared "
            "in writing by legal review and the selected provider."
        ),
    }
