"""Directional foundation test connection: backend -> frontend."""

SOURCE_ECOSYSTEM = "backend"
TARGET_ECOSYSTEM = "frontend"
CONNECTION_TYPE = "foundation"
EXPECTED_FOLDER = "test_backend_foundation_to_frontend_foundation_connected"


def validate_connection_metadata():
    assert SOURCE_ECOSYSTEM in {"backend", "frontend", "root"}
    assert TARGET_ECOSYSTEM in {"backend", "frontend", "root"}
    assert SOURCE_ECOSYSTEM != TARGET_ECOSYSTEM
    assert CONNECTION_TYPE in {"foundation", "infrastructure"}
    assert EXPECTED_FOLDER == (f"test_{SOURCE_ECOSYSTEM}_{CONNECTION_TYPE}_to_{TARGET_ECOSYSTEM}_{CONNECTION_TYPE}_connected")
    return True


if __name__ == "__main__":
    print("metadata_valid:", validate_connection_metadata())
