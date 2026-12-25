"""Read-only adapter for Bada Business catalog resources.

This adapter does not authenticate, perform account or payment operations,
or claim a live Bada Business connection. Catalog data is supplied by the
owning application.
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any


class BadaBusinessPYAdapter:
    """Expose a supplied Bada Business resource catalog in read-only mode."""

    _SEARCH_FIELDS = ("id", "name", "type", "url")

    def __init__(self, links: Sequence[Mapping[str, Any]] = ()) -> None:
        self._links = [dict(link) for link in links]

    def catalog(self) -> dict[str, Any]:
        """Return catalog metadata and the supplied resource links."""
        return {
            "provider": "BADA_BUSINESS",
            "mode": "READ_ONLY_RESOURCE_CATALOG",
            "connected": False,
            "links": list(self._links),
            "count": len(self._links),
        }

    def search(self, query: str) -> list[dict[str, Any]]:
        """Search supplied catalog records by id, name, type, or URL."""
        needle = query.strip().casefold()
        if not needle:
            return list(self._links)

        matches: list[dict[str, Any]] = []
        for link in self._links:
            for field in self._SEARCH_FIELDS:
                value = link.get(field)
                if isinstance(value, (str, int, float, bool)) and needle in str(value).casefold():
                    matches.append(link)
                    break
        return matches
