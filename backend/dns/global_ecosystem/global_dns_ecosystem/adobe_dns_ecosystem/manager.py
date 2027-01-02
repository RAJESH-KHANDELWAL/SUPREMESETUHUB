"""Inventory HTTPS hostnames from documented Adobe endpoints without DNS lookups."""

from urllib.parse import urlsplit

from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.manager import get_manager


def endpoint_hosts():
    hosts = set()
    for family in get_manager().list_families():
        for entry in family.get("endpoint_catalog", []):
            url = urlsplit(entry.get("base_url") or "")
            if url.scheme == "https" and url.hostname and "{" not in url.hostname:
                hosts.add(url.hostname)
    return sorted(hosts)
