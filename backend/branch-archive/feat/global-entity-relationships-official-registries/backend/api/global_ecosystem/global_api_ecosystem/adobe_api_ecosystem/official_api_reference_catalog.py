"""Verified Adobe Experience Platform API reference names.

Source: https://developer.adobe.com/experience-platform-apis/
Adobe Developer Console is the live discovery surface for the wider API, Events,
Plugins and SDK inventory; this file does not claim to enumerate all Adobe APIs.
"""
SOURCE_URL = "https://developer.adobe.com/experience-platform-apis/"
DEVELOPER_CONSOLE_URL = "https://developer.adobe.com/developer-console/docs/guides/apis-and-services"
CATALOGUE_SNAPSHOT_DATE = "2026-11-30"
API_NAMES = [
    'Access Control API',
    'Audit Query API',
    'Batch Ingestion API',
    'Catalog Service API',
    'Data Access API',
    'Data Distiller Authorization API',
    'Data Hygiene API',
    'Data Prep API',
    'Dataset Service API',
    'Destination Authoring API (Destination SDK)',
    'Flow Service API - Sources',
    'Flow Service API - Destinations',
    'Identity Service API',
    'MTLS Service API',
    'Observability Insights API',
    'Policy Service API',
    'Privacy Service API',
    'Query Service API',
    'Reactor API',
    'Real-time Customer Profile API',
    'Sandbox API',
    'Schema Registry API',
    'Segmentation Service API',
    'Sensei Machine Learning API',
    'Streaming Ingestion API',
    'Unified Tags API'
]

def get_catalog():
    return tuple({
        "name": name,
        "vendor": "Adobe",
        "product_family": "Adobe Experience Platform",
        "source_url": SOURCE_URL,
        "api_status": "OFFICIAL_REFERENCE_LISTED",
        "live_connection_verified": False,
        "authentication_configured": False,
    } for name in API_NAMES)
