"""Canonical Adobe Core inventory derived from the Adobe runtime catalog."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any
from .official_source_registry import is_allowed_official_url

_RECONCILIATION_PATH = Path(__file__).with_name("ADOBE_CORE_PACKAGE_RECONCILIATION.json")
_RECONCILIATION = json.loads(_RECONCILIATION_PATH.read_text(encoding="utf-8"))
_EVIDENCE_BY_KEY = {
    item["product_key"]: item
    for item in _RECONCILIATION.get("canonical_catalog_packages", [])
}

_SOURCE = (
    ("creative_cloud", "Adobe Creative Cloud", "Creative apps, shared libraries, collaboration and cloud services."),
    ("photoshop", "Adobe Photoshop", "Raster imaging, compositing, generative edits and export workflows."),
    ("illustrator", "Adobe Illustrator", "Vector illustration, typography and artwork workflows."),
    ("premiere_pro", "Adobe Premiere", "Video editing, timelines, captions and delivery workflows."),
    ("after_effects", "Adobe After Effects", "Motion graphics, compositing and rendering workflows."),
    ("acrobat_pdf", "Adobe Acrobat and PDF", "PDF authoring, editing, conversion, accessibility and document workflows."),
    ("indesign", "Adobe InDesign", "Page layout, preflight, publishing and print production."),
    ("lightroom", "Adobe Lightroom", "Photo organization, editing, presets, sync and delivery."),
    ("adobe_express", "Adobe Express", "Template-based design, social content and quick creation."),
    ("adobe_fonts", "Adobe Fonts", "Font discovery, activation, licensing metadata and typography."),
    ("adobe_stock", "Adobe Stock", "Stock asset discovery, licensing, attribution and management."),
    ("substance_3d", "Adobe Substance 3D", "3D material authoring, painting, modeling, staging and rendering."),
    ("adobe_xd", "Adobe XD", "UX design, prototypes and handoff; official product is in maintenance mode."),
    ("frame_io", "Frame.io", "Media collaboration, review, comments and approvals."),
    ("collaboration", "Adobe Collaboration", "Cross-product sharing, coediting, review and approvals."),
    ("firefly", "Adobe Firefly", "Generative AI capabilities, model metadata and usage policy."),
    ("experience_cloud", "Adobe Experience Cloud", "Enterprise customer experience, data, content and journeys."),
    ("commerce", "Adobe Commerce", "B2B/B2C catalog, storefront, checkout and operations."),
    ("analytics", "Adobe Analytics", "Digital analytics, event taxonomies, reporting and measurement."),
    ("marketo", "Marketo Engage", "Lead management, account-based marketing and campaign automation."),
    ("aem", "Adobe Experience Manager", "Sites, assets, forms, guides, content and publishing."),
    ("admin_console", "Adobe Admin Console", "Enterprise users, groups, product profiles and administration."),
    ("identity_and_access", "Adobe Identity and Access", "Identity federation, SSO, provisioning and access reviews."),
    ("licensing_and_entitlements", "Adobe Licensing and Entitlements", "Plans, seats, usage, renewals and license governance."),
    ("developer_platform", "Adobe Developer Platform", "Developer projects, API products, OAuth scopes and webhooks."),
    ("automation_and_workflows", "Adobe Automation and Workflows", "Cross-product workflow definitions and orchestration."),
    ("assets_and_dam", "Adobe Assets and DAM", "Asset metadata, rights, versions, renditions and retention."),
    ("publishing_and_delivery", "Adobe Publishing and Delivery", "Export, packaging, publishing, distribution and delivery."),
    ("accessibility", "Adobe Accessibility", "Accessible documents, captions, contrast and validation."),
    ("localization", "Adobe Localization", "Locales, languages, scripts, translation and regional publishing."),
    ("security_and_compliance", "Adobe Security and Compliance", "Security, privacy, governance, audit and compliance."),
    ("regional", "Adobe Regional Services", "Regional availability, language and data residency metadata."),
)
_CLASSIFICATION = {
    "creative_cloud": ("PRODUCT_FAMILY", "OFFICIAL_PRODUCT_FAMILY"),
    "photoshop": ("PRODUCT", "OFFICIAL_PRODUCT"),
    "illustrator": ("PRODUCT", "OFFICIAL_PRODUCT"),
    "premiere_pro": ("PRODUCT", "OFFICIAL_PRODUCT_NAME_PREMIERE"),
    "after_effects": ("PRODUCT", "OFFICIAL_PRODUCT"),
    "acrobat_pdf": ("PRODUCT_FAMILY", "OFFICIAL_PRODUCT_FAMILY"),
    "indesign": ("PRODUCT", "OFFICIAL_PRODUCT"),
    "lightroom": ("PRODUCT_FAMILY", "OFFICIAL_PRODUCT_FAMILY"),
    "adobe_express": ("PRODUCT", "OFFICIAL_PRODUCT"),
    "adobe_fonts": ("PRODUCT_SERVICE", "OFFICIAL_PRODUCT_SERVICE"),
    "adobe_stock": ("PRODUCT_SERVICE", "OFFICIAL_PRODUCT_SERVICE"),
    "substance_3d": ("PRODUCT_FAMILY", "OFFICIAL_PRODUCT_FAMILY"),
    "adobe_xd": ("PRODUCT_MAINTENANCE_MODE", "OFFICIAL_PRODUCT_MAINTENANCE_MODE"),
    "frame_io": ("PRODUCT_SERVICE", "OFFICIAL_PRODUCT_SERVICE"),
    "collaboration": ("CROSS_PRODUCT_CAPABILITY", "NOT_A_STANDALONE_PRODUCT"),
    "firefly": ("PRODUCT_FAMILY", "OFFICIAL_PRODUCT_FAMILY"),
    "experience_cloud": ("PRODUCT_FAMILY", "OFFICIAL_PRODUCT_FAMILY"),
    "commerce": ("PRODUCT", "OFFICIAL_BUSINESS_PRODUCT"),
    "analytics": ("PRODUCT", "OFFICIAL_BUSINESS_PRODUCT"),
    "marketo": ("PRODUCT", "OFFICIAL_BUSINESS_PRODUCT"),
    "aem": ("PRODUCT_FAMILY", "OFFICIAL_PRODUCT_FAMILY"),
    "admin_console": ("ADMIN_PLATFORM_CAPABILITY", "OFFICIAL_ADMIN_PLATFORM"),
    "identity_and_access": ("IDENTITY_PLATFORM_CAPABILITY", "OFFICIAL_PLATFORM_CAPABILITY"),
    "licensing_and_entitlements": ("ENTITLEMENT_GOVERNANCE_CAPABILITY", "OFFICIAL_PLATFORM_CAPABILITY"),
    "developer_platform": ("DEVELOPER_PLATFORM", "OFFICIAL_DEVELOPER_PLATFORM"),
    "automation_and_workflows": ("CROSS_PRODUCT_CAPABILITY", "NOT_A_STANDALONE_PRODUCT"),
    "assets_and_dam": ("CROSS_PRODUCT_CAPABILITY", "PRODUCT_CAPABILITY_WITHIN_AEM_AND_CREATIVE_CLOUD"),
    "publishing_and_delivery": ("CROSS_PRODUCT_CAPABILITY", "NOT_A_STANDALONE_PRODUCT"),
    "accessibility": ("CROSS_PRODUCT_CAPABILITY", "NOT_A_STANDALONE_PRODUCT"),
    "localization": ("CROSS_PRODUCT_CAPABILITY", "NOT_A_STANDALONE_PRODUCT"),
    "security_and_compliance": ("CROSS_PRODUCT_CAPABILITY", "NOT_A_STANDALONE_PRODUCT"),
    "regional": ("REGIONAL_PLATFORM_CAPABILITY", "NOT_A_STANDALONE_PRODUCT"),
}

_MODULE_OVERRIDES = {
    "creative_cloud":"adobe_creative_cloud_core_ecosystem",
    "acrobat_pdf":"adobe_pdf_services_core_ecosystem",
    "frame_io":"adobe_video_frameio_core_ecosystem",
    "firefly":"adobe_firefly_services_core_ecosystem",
    "experience_cloud":"adobe_experience_platform_core_ecosystem",
    "commerce":"adobe_commerce_core_ecosystem",
    "identity_and_access":"adobe_oauth_identity_core_ecosystem",
    "assets_and_dam":"adobe_creative_cloud_assets_core_ecosystem",
}

def get_adobe_core_catalog() -> dict[str, Any]:
    children=[]
    for key,name,description in _SOURCE:
        module=_MODULE_OVERRIDES.get(key, f"adobe_{key.removeprefix('adobe_')}_core_ecosystem")
        # Map only to a matching, distinct Adobe API family. Umbrella products
        # and additional API surfaces remain unmapped until their own contracts
        # are integrated; never infer that Experience Platform covers them.
        api_family_map = {
            "acrobat_pdf": ("adobe_pdf_services_api_ecosystem", "adobe_acrobat_sign_api_ecosystem"),
            "frame_io": ("adobe_video_frameio_api_ecosystem",),
            "firefly": ("adobe_firefly_services_api_ecosystem",),
            "commerce": ("adobe_commerce_api_ecosystem",),
            "adobe_stock": ("adobe_stock_api_ecosystem",),
            "analytics": ("adobe_analytics_api_ecosystem",),
            "assets_and_dam": ("adobe_creative_cloud_assets_api_ecosystem",),
            "identity_and_access": ("adobe_oauth_identity_ecosystem",),
        }
        api_families = api_family_map.get(key, ())
        api_refs = [f"backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/{family}" for family in api_families]
        classification, official_status = _CLASSIFICATION[key]
        evidence_record = _EVIDENCE_BY_KEY.get(key)
        if evidence_record is None:
            raise ValueError(f"MISSING_ADOBE_CORE_PROVENANCE: {key}")
        evidence = evidence_record.get("evidence", {})
        if (
            evidence.get("authority") != "ADOBE_FIRST_PARTY"
            or not evidence.get("source_url")
            or not is_allowed_official_url(evidence["source_url"])
        ):
            raise ValueError(f"INVALID_ADOBE_CORE_PROVENANCE: {key}")
        if evidence_record.get("classification") != classification:
            raise ValueError(f"ADOBE_CORE_CLASSIFICATION_DRIFT: {key}")
        children.append({"ecosystem_id":f"ADOBE-{key.upper().replace('_','-')}-CORE-ECOSYSTEM","name":name,"product_key":key,"description":description,"classification":classification,"official_status":official_status,"source_url":evidence["source_url"],"source_checked_on":evidence.get("checked_on"),"source_authority":evidence["authority"],"source_basis":evidence.get("basis"),"recommended_action":evidence_record.get("recommended_action"),"standalone_product":classification in {"PRODUCT","PRODUCT_FAMILY","PRODUCT_SERVICE","PRODUCT_MAINTENANCE_MODE"},"core_module":module,"api_catalog_refs":api_refs,"api_catalog_ref":api_refs[0] if api_refs else None,"api_mapping_status":"FAMILY_CATALOG_MAPPED_NOT_ENTITLEMENT_VERIFIED" if api_refs else "NO_DIRECT_API_FAMILY_MAPPED","capabilities":[],"status":"CORE_SCAFFOLDED","enabled":True,"catalog_registered":True,"runtime_enabled":False,"package_scaffolded":True,"live_connection_verified":False})
    return {"ecosystem_id":"ADOBE-CORE-ECOSYSTEM","name":"ADOBE CORE ECOSYSTEM","provider":"adobe","status":"CORE_CATALOG_AVAILABLE","source_catalog":"backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/catalog.py","api_catalog_ref":"backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem","product_domain_count":len(children),"package_scaffolded_count":len(children),"live_connections_verified":0,"children":children}
