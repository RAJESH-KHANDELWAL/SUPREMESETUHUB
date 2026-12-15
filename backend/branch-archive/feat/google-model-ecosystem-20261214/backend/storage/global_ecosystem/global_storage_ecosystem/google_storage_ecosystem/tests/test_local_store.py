"""Regression tests for the application-owned local JSON storage adapter."""
import json
import tempfile
from pathlib import Path

import pytest

from ..local_store import LocalJSONStore


def test_store_round_trip_overwrite_and_list_keys():
    with tempfile.TemporaryDirectory() as directory:
        store = LocalJSONStore(directory)
        store.put("catalog", "first", {"version": 1})
        store.put("catalog", "second", {"version": 2})
        store.put("catalog", "first", {"version": 3})

        assert store.get("catalog", "first") == {"version": 3}
        assert store.list_keys("catalog") == ["first", "second"]
        assert store.delete("catalog", "second") is True
        assert store.delete("catalog", "second") is False
        assert store.list_keys("catalog") == ["first"]


@pytest.mark.parametrize("namespace,key", [
    ("../outside", "record"),
    ("catalog", "../outside"),
    ("", "record"),
    ("catalog", ""),
    ("bad/name", "record"),
    ("catalog", "bad/name"),
])
def test_store_rejects_unsafe_path_segments(namespace, key):
    with tempfile.TemporaryDirectory() as directory:
        store = LocalJSONStore(directory)
        with pytest.raises(ValueError):
            store.put(namespace, key, {"safe": True})


def test_store_rejects_non_object_values():
    with tempfile.TemporaryDirectory() as directory:
        store = LocalJSONStore(directory)
        with pytest.raises(TypeError, match="STORAGE_VALUE_MUST_BE_A_JSON_OBJECT"):
            store.put("catalog", "invalid", ["not", "an", "object"])


def test_store_rejects_resolved_path_escape_through_symlink():
    with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryDirectory() as outside:
        root = Path(directory)
        (root / "escape").symlink_to(Path(outside), target_is_directory=True)
        store = LocalJSONStore(root)
        with pytest.raises(ValueError, match="STORAGE_PATH_ESCAPES_ROOT"):
            store.put("escape", "record", {"safe": True})
        assert not (Path(outside) / "record.json").exists()


def test_store_rejects_non_object_json_on_read():
    with tempfile.TemporaryDirectory() as directory:
        store = LocalJSONStore(directory)
        path = Path(directory) / "catalog" / "corrupt.json"
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps(["not", "an", "object"]), encoding="utf-8")
        with pytest.raises(ValueError, match="STORED_RECORD_MUST_BE_A_JSON_OBJECT"):
            store.get("catalog", "corrupt")
