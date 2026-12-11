"""Regression tests for the local content-addressed object store."""
import hashlib
import json
import tempfile
from pathlib import Path

import pytest

from ..object_store.file_object_store import FileObjectStore


def test_put_get_metadata_and_content_addressed_deduplication():
    with tempfile.TemporaryDirectory() as directory:
        store = FileObjectStore(directory)
        first = store.put_bytes("profile-image", b"image-bytes")
        second = store.put_bytes("backup-image", b"image-bytes")

        assert first["sha256"] == hashlib.sha256(b"image-bytes").hexdigest()
        assert second["sha256"] == first["sha256"]
        assert store.get_bytes("profile-image") == b"image-bytes"
        assert store.get_metadata("backup-image")["bytes"] == len(b"image-bytes")
        assert store.list_keys() == ["backup-image", "profile-image"]


def test_overwrite_and_delete_preserve_shared_blob_until_last_reference():
    with tempfile.TemporaryDirectory() as directory:
        store = FileObjectStore(directory)
        shared = store.put_bytes("first", b"shared")
        store.put_bytes("second", b"shared")
        replacement = store.put_bytes("first", b"new")

        assert store.get_bytes("first") == b"new"
        assert store.get_bytes("second") == b"shared"
        assert store.delete("first") is True
        assert store.get_bytes("second") == b"shared"
        assert Path(shared["path"]).exists()
        assert not Path(replacement["path"]).exists()
        assert store.delete("second") is True
        assert store.delete("second") is False
        assert not Path(shared["path"]).exists()


@pytest.mark.parametrize("key", ["", "../escape", "a/b", "a\\b", ".", "..", ".hidden"])
def test_object_store_rejects_unsafe_keys(key):
    with tempfile.TemporaryDirectory() as directory:
        store = FileObjectStore(directory)
        with pytest.raises(ValueError, match="INVALID_OBJECT_KEY"):
            store.put_bytes(key, b"payload")


def test_object_store_rejects_non_bytes_payload():
    with tempfile.TemporaryDirectory() as directory:
        store = FileObjectStore(directory)
        with pytest.raises(TypeError, match="OBJECT_CONTENT_MUST_BE_BYTES"):
            store.put_bytes("record", "not bytes")


def test_object_store_detects_corrupted_blob():
    with tempfile.TemporaryDirectory() as directory:
        store = FileObjectStore(directory)
        result = store.put_bytes("record", b"original")
        Path(result["path"]).write_bytes(b"tampered")
        with pytest.raises(ValueError, match="OBJECT_CHECKSUM_MISMATCH"):
            store.get_bytes("record")


def test_object_store_rejects_index_symlink_escape():
    with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryDirectory() as outside:
        root = Path(directory)
        store = FileObjectStore(root)
        store.index_root.rmdir()
        store.index_root.symlink_to(Path(outside), target_is_directory=True)
        with pytest.raises(ValueError, match="OBJECT_PATH_ESCAPES_ROOT"):
            store.put_bytes("record", b"payload")
        assert not list(Path(outside).iterdir())
