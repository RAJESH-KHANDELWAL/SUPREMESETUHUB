"""Bada Business links domain namespace."""

from .platform_links import PLATFORM_LINKS, list_platform_links
from .link_registry import (
    get_link_registry,
    list_all_links,
    get_link,
    list_links_by_group,
)

__all__ = [
    "PLATFORM_LINKS", "list_platform_links",
    "get_link_registry", "list_all_links", "get_link", "list_links_by_group",
]
