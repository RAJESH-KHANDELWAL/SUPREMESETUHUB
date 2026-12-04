"""Parser and facade for Google's official API Discovery Directory and documents."""
from __future__ import annotations
from typing import Any

DISCOVERY_DIRECTORY_URL = "https://www.googleapis.com/discovery/v1/apis"
DISCOVERY_DOCUMENTATION_URL = "https://developers.google.com/discovery/v1/getting_started"

def normalize_discovery_directory(document: dict[str, Any]) -> list[dict[str, Any]]:
    if not isinstance(document, dict):
        raise TypeError("DISCOVERY_DOCUMENT_MUST_BE_AN_OBJECT")
    items = document.get("items", [])
    if not isinstance(items, list):
        raise ValueError("DISCOVERY_ITEMS_MUST_BE_A_LIST")
    normalized: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in items:
        if not isinstance(item, dict):
            continue
        api_id, name, version = item.get("id"), item.get("name"), item.get("version")
        if not all(isinstance(v, str) and v.strip() for v in (api_id, name, version)) or api_id in seen:
            continue
        seen.add(api_id)
        normalized.append({
            "api_id": api_id, "api_name": name, "version": version,
            "title": item.get("title"), "description": item.get("description"),
            "discovery_rest_url": item.get("discoveryRestUrl"),
            "documentation_url": item.get("documentationLink"),
            "discovery_link": item.get("discoveryLink"),
            "icons": item.get("icons"), "labels": item.get("labels", []),
            "preferred": item.get("preferred"), "kind": item.get("kind"),
            "source_url": DISCOVERY_DIRECTORY_URL,
            "verification_status": "OFFICIAL_DIRECTORY_ENTRY",
            "live_connection_verified": False,
        })
    return normalized

def normalize_discovery_document(doc: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(doc, dict):
        raise TypeError("DISCOVERY_DOCUMENT_MUST_BE_AN_OBJECT")
    name, version = doc.get("name"), doc.get("version")
    if not isinstance(name, str) or not name.strip() or not isinstance(version, str) or not version.strip():
        raise ValueError("API_NAME_AND_VERSION_REQUIRED")
    resources, schemas = doc.get("resources", {}), doc.get("schemas", {})
    auth, parameters = doc.get("auth", {}), doc.get("parameters", {})
    if not all(isinstance(x, dict) for x in (resources, schemas, auth, parameters)):
        raise ValueError("DISCOVERY_SECTIONS_MUST_BE_OBJECTS")
    methods: list[dict[str, Any]] = []
    def add_methods(tree: dict[str, Any], prefix: str = "") -> None:
        for key, node in sorted(tree.items()):
            if not isinstance(node, dict):
                continue
            path = f"{prefix}.{key}" if prefix else key
            for method_id, method in sorted((node.get("methods") or {}).items()):
                if isinstance(method, dict):
                    methods.append({"resource_path": path, "method_id": method_id, **method})
            child = node.get("resources", {})
            if isinstance(child, dict):
                add_methods(child, path)
    for method_id, method in sorted((doc.get("methods") or {}).items()):
        if isinstance(method, dict):
            methods.append({"resource_path": "", "method_id": method_id, **method})
    add_methods(resources)
    oauth = auth.get("oauth2", {})
    scopes = oauth.get("scopes", {}) if isinstance(oauth, dict) else {}
    return {
        "api_id": doc.get("id") or f"{name}:{version}",
        "api_name": name, "version": version, "title": doc.get("title"),
        "description": doc.get("description"), "canonical_name": doc.get("canonicalName"),
        "revision": doc.get("revision"), "protocol": doc.get("protocol"),
        "root_url": doc.get("rootUrl"), "base_url": doc.get("baseUrl"),
        "base_path": doc.get("basePath"), "service_path": doc.get("servicePath"),
        "endpoints": doc.get("endpoints", []), "common_parameters": parameters,
        "auth_scopes": [{"scope": key, "description": val.get("description") if isinstance(val, dict) else None}
                        for key, val in sorted(scopes.items())],
        "methods": methods, "schemas": schemas, "features": doc.get("features", []),
        "method_count": len(methods), "schema_count": len(schemas),
        "source_url": doc.get("selfLink") or doc.get("discoveryRestUrl") or DISCOVERY_DIRECTORY_URL,
        "live_connection_verified": False,
    }

class GoogleOfficialAPICatalogManager:
    PROVIDER = "GOOGLE"
    LAYER = "API"
    def status(self) -> dict[str, Any]:
        return {
            "provider": self.PROVIDER, "layer": self.LAYER,
            "discovery_directory_url": DISCOVERY_DIRECTORY_URL,
            "documentation_url": DISCOVERY_DOCUMENTATION_URL,
            "requires_official_directory_payload": True,
            "network_fetch_performed": False, "live_api_connection_verified": False,
        }
    def list_apis(self, discovery_document: dict[str, Any]) -> list[dict[str, Any]]:
        return normalize_discovery_directory(discovery_document)
    def inspect_api(self, discovery_document: dict[str, Any]) -> dict[str, Any]:
        return normalize_discovery_document(discovery_document)
