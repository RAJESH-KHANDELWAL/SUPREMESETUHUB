"""Adobe API provider manager backed by family contracts and entitlement requirements."""
import json
from pathlib import Path

FAMILIES = (
    "adobe_acrobat_sign_api_ecosystem",
    "adobe_analytics_api_ecosystem",
    "adobe_commerce_api_ecosystem",
    "adobe_creative_cloud_assets_api_ecosystem",
    "adobe_experience_platform_api_ecosystem",
    "adobe_firefly_services_api_ecosystem",
    "adobe_oauth_identity_ecosystem",
    "adobe_pdf_services_api_ecosystem",
    "adobe_video_frameio_api_ecosystem",
    "adobe_stock_api_ecosystem",
)
ROOT = Path(__file__).parent


class AdobeAPIManager:
    def _entitlement_matrix(self):
        data = json.loads((ROOT / "entitlement_requirements.json").read_text(encoding="utf-8"))
        if data.get("provider") != "Adobe" or len(data.get("families", [])) != len(FAMILIES):
            raise ValueError("ADOBE_ENTITLEMENT_MATRIX_INVALID")
        if {item.get("id") for item in data["families"]} != set(FAMILIES):
            raise ValueError("ADOBE_ENTITLEMENT_FAMILY_MISMATCH")
        return data

    def list_families(self):
        matrix = self._entitlement_matrix()
        requirements = {item["id"]: item for item in matrix["families"]}
        result = []
        for name in FAMILIES:
            data = json.loads((ROOT / name / "api_contract.json").read_text(encoding="utf-8"))
            if data.get("provider") != "adobe":
                raise ValueError("ADOBE_API_CONTRACT_PROVIDER_MISMATCH")
            catalog = data.get("endpoint_catalog", [])
            audit = data.get("catalog_audit", {})
            if not isinstance(catalog, list):
                raise ValueError("ADOBE_ENDPOINT_CATALOG_MUST_BE_A_LIST")
            if audit and audit.get("endpoint_count") != len(catalog):
                raise ValueError("ADOBE_ENDPOINT_CATALOG_AUDIT_COUNT_MISMATCH")
            data["folder"] = name
            data["endpoint_catalog_count"] = len(catalog)
            data["entitlement_requirements"] = requirements[name]
            data["authentication_configured"] = False
            data["api_calls_performed"] = 0
            result.append(data)
        return result

    def status(self):
        items = self.list_families()
        return {
            "success": True,
            "provider": "Adobe",
            "layer": "API",
            "family_count": len(items),
            "official_references_recorded": sum(bool(item.get("official_documentation_url")) for item in items),
            "entitlement_requirements_documented": sum(bool(item["entitlement_requirements"].get("access_gate")) for item in items),
            "account_entitlements_verified": sum(item["entitlement_requirements"]["entitlement_status"] == "VERIFIED" for item in items),
            "product_profile_status_verified": sum(item["entitlement_requirements"]["product_profile_status"] == "VERIFIED" for item in items),
            "endpoint_catalogs_populated": sum(bool(item.get("endpoint_catalog")) for item in items),
            "endpoint_catalog_entries_total": sum(item["endpoint_catalog_count"] for item in items),
            "endpoint_catalogs_partial": sum(item.get("catalog_audit", {}).get("completeness") == "PARTIAL_NOT_FULL_REFERENCE_ENUMERATION" for item in items),
            "authentication_configured": False,
            "live_api_connections_verified": sum(bool(item.get("live_connection_verified")) for item in items),
            "api_calls_performed": 0,
            "data_policy": "ADOBE_OFFICIAL_PUBLIC_DOCUMENTATION_ONLY",
            "families": items,
        }


def get_manager():
    return AdobeAPIManager()


__all__ = ["AdobeAPIManager", "FAMILIES", "get_manager"]
