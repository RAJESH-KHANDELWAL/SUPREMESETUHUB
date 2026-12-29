from __future__ import annotations

"""Structural smoke test for WORDPRESS ALIAS ecosystem."""
from pathlib import Path

def test_ci_python_and_php_entrypoints_exist():
    root = Path.cwd()
    assert (root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_wordpress_ecosystem/ci_backend_wordpress_ecosystem.py").is_file()
    assert (root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_wordpress_ecosystem/ci_backend_wordpress_ecosystem.php").is_file()


import pytest

from backend.wordpress import (
    WordPressConnectionConfig,
    WordPressController,
    WordPressDatabaseConnection,
    WordPressRegistry,
    WordPressService,
    WordPressSite,
)
from backend.wordpress.rest_api import WordPressRestConfig, WordPressRestClient
from backend.wordpress.service import WordPressService as Service


def test_wordpress_public_package_exports_expected_components():
    assert WordPressConnectionConfig is not None
    assert WordPressDatabaseConnection is not None
    assert WordPressController is not None
    assert WordPressRegistry is not None
    assert WordPressService is Service
    assert WordPressSite is not None


def test_rest_config_uses_registered_site_environment(monkeypatch):
    monkeypatch.setenv("WORDPRESS_SITE_URL", "https://example.com/")
    monkeypatch.setenv("WORDPRESS_USERNAME", "api-user")
    monkeypatch.setenv("WORDPRESS_APPLICATION_PASSWORD", "private-app-password")

    config = WordPressRestConfig.from_environment("rajeshkhandelwalofficial")

    assert config.base_url == "https://example.com"
    assert config.username == "api-user"
    assert config.application_password == "private-app-password"


def test_rest_config_rejects_unregistered_site():
    with pytest.raises(ValueError, match="WORDPRESS_SITE_NOT_REGISTERED"):
        WordPressRestConfig.from_environment("unknown-site")


def test_rest_config_requires_https(monkeypatch):
    monkeypatch.setenv("WORDPRESS_SITE_URL", "http://example.com")
    monkeypatch.setenv("WORDPRESS_USERNAME", "api-user")
    monkeypatch.setenv("WORDPRESS_APPLICATION_PASSWORD", "private-app-password")

    with pytest.raises(RuntimeError, match="must use HTTPS"):
        WordPressRestConfig.from_environment("rajeshkhandelwalofficial")


def test_rest_config_reports_missing_environment_names(monkeypatch):
    for name in (
        "WORDPRESS_SITE_URL",
        "WORDPRESS_USERNAME",
        "WORDPRESS_APPLICATION_PASSWORD",
    ):
        monkeypatch.delenv(name, raising=False)

    with pytest.raises(RuntimeError, match="WORDPRESS_SITE_URL"):
        WordPressRestConfig.from_environment("rajeshkhandelwalofficial")


def test_service_reports_unknown_site_without_opening_database():
    class EmptyRegistry:
        def get(self, site_id):
            return None

        def list_sites(self):
            return []

    service = Service(registry=EmptyRegistry())

    result = service.connect_site("missing-site", "WORDPRESS")

    assert result == {
        "success": False,
        "status": "SITE_NOT_FOUND",
        "site_id": "missing-site",
    }


def test_service_health_reports_not_connected_without_live_connection():
    class EmptyRegistry:
        def get(self, site_id):
            return None

        def list_sites(self):
            return []

    service = Service(registry=EmptyRegistry())

    assert service.health("missing-site") == {
        "success": False,
        "status": "NOT_CONNECTED",
        "site_id": "missing-site",
    }
    assert service.check_wordpress("missing-site") == {
        "success": False,
        "status": "NOT_CONNECTED",
        "site_id": "missing-site",
    }


import pytest

from backend.wordpress.connection import (
    WordPressConnectionConfig,
    WordPressDatabaseConnection,
)


def set_db_env(monkeypatch, prefix="WORDPRESS"):
    monkeypatch.setenv(f"{prefix}_DB_HOST", "mysql.example.test")
    monkeypatch.setenv(f"{prefix}_DB_NAME", "wordpress_db")
    monkeypatch.setenv(f"{prefix}_READONLY_DB_USER", "wordpress_reader")
    monkeypatch.setenv(f"{prefix}_READONLY_DB_PASSWORD", "test-password")
    monkeypatch.setenv(f"{prefix}_PRIMARY_DB_USER", "wordpress_application")
    monkeypatch.setenv(f"{prefix}_DB_PORT", "3306")
    monkeypatch.setenv(f"{prefix}_TABLE_PREFIX", "wp_")


def test_config_reads_private_environment_without_changing_password(monkeypatch):
    set_db_env(monkeypatch)
    monkeypatch.setenv("WORDPRESS_READONLY_DB_PASSWORD", " password with spaces ")

    config = WordPressConnectionConfig.from_environment(
        "rajeshkhandelwalofficial",
        "rajeshkhandelwalofficial.com",
        "WORDPRESS",
    )

    assert config.database_host == "mysql.example.test"
    assert config.database_name == "wordpress_db"
    assert config.database_password == " password with spaces "
    assert config.database_user == "wordpress_reader"
    assert config.table_prefix == "wp_"
    assert config.ssl_enabled is True


def test_config_rejects_unknown_environment_prefix(monkeypatch):
    set_db_env(monkeypatch)
    with pytest.raises(ValueError, match="WORDPRESS_ENVIRONMENT_PREFIX_NOT_ALLOWED"):
        WordPressConnectionConfig.from_environment(
            "unknown", "example.test", "UNTRUSTED_PREFIX"
        )


def test_config_rejects_primary_application_database_user(monkeypatch):
    set_db_env(monkeypatch)
    monkeypatch.setenv("WORDPRESS_READONLY_DB_USER", "WordPress_Application")
    monkeypatch.setenv("WORDPRESS_PRIMARY_DB_USER", "wordpress_application")

    with pytest.raises(
        ValueError,
        match="WORDPRESS_READONLY_DB_USER_MUST_DIFFER_FROM_PRIMARY",
    ):
        WordPressConnectionConfig.from_environment(
            "rajeshkhandelwalofficial",
            "rajeshkhandelwalofficial.com",
            "WORDPRESS",
        )


def test_config_rejects_invalid_table_prefix(monkeypatch):
    set_db_env(monkeypatch)
    monkeypatch.setenv("WORDPRESS_TABLE_PREFIX", "wp_; DROP TABLE users;--")

    with pytest.raises(ValueError, match="TABLE_PREFIX_INVALID"):
        WordPressConnectionConfig.from_environment(
            "rajeshkhandelwalofficial",
            "rajeshkhandelwalofficial.com",
            "WORDPRESS",
        )


def test_config_reports_missing_environment_names_only(monkeypatch):
    for name in (
        "WORDPRESS_DB_HOST",
        "WORDPRESS_DB_NAME",
        "WORDPRESS_READONLY_DB_USER",
        "WORDPRESS_READONLY_DB_PASSWORD",
        "WORDPRESS_PRIMARY_DB_USER",
    ):
        monkeypatch.delenv(name, raising=False)

    with pytest.raises(RuntimeError, match="WORDPRESS_DB_HOST"):
        WordPressConnectionConfig.from_environment(
            "rajeshkhandelwalofficial",
            "rajeshkhandelwalofficial.com",
            "WORDPRESS",
        )


class FakeCursor:
    def __init__(self, connection=None):
        self.connection = connection
        self.last_query = ""
        self.last_params = None
        self.closed = False

    def execute(self, query, params=None):
        self.last_query = query
        self.last_params = params
        if self.connection is not None:
            self.connection.queries.append(query)

    def fetchone(self):
        if "information_schema.tables" in self.last_query:
            return (1,)
        return (1,)

    def close(self):
        self.closed = True


class FakeConnection:
    def __init__(self):
        self.queries = []
        self.cursor_instance = FakeCursor(self)
        self.closed = False

    def is_connected(self):
        return not self.closed

    def ping(self, reconnect=False, attempts=1, delay=0):
        return None

    def cursor(self):
        return self.cursor_instance

    def close(self):
        self.closed = True


def test_health_uses_safe_select_and_closes_cursor(monkeypatch):
    set_db_env(monkeypatch)
    config = WordPressConnectionConfig.from_environment(
        "rajeshkhandelwalofficial",
        "rajeshkhandelwalofficial.com",
        "WORDPRESS",
    )
    connection = WordPressDatabaseConnection(config)
    fake = FakeConnection()
    connect_kwargs = {}
    def fake_connect(**kwargs):
        connect_kwargs.update(kwargs)
        return fake
    monkeypatch.setattr(
        "backend.wordpress.connection.mysql.connector.connect",
        fake_connect,
    )

    result = connection.health()

    assert result["success"] is True
    assert result["status"] == "CONNECTED"
    assert fake.queries == ["SET SESSION TRANSACTION READ ONLY", "SELECT 1"]
    assert fake.cursor_instance.closed is True
    assert connect_kwargs["user"] == "wordpress_reader"
    assert connect_kwargs["password"] == "test-password"


def test_connection_fails_closed_if_read_only_session_cannot_be_enabled(monkeypatch):
    set_db_env(monkeypatch)
    config = WordPressConnectionConfig.from_environment(
        "rajeshkhandelwalofficial",
        "rajeshkhandelwalofficial.com",
        "WORDPRESS",
    )
    connection = WordPressDatabaseConnection(config)

    class RejectReadOnlyCursor(FakeCursor):
        def execute(self, query, params=None):
            if query == "SET SESSION TRANSACTION READ ONLY":
                raise RuntimeError("read-only mode unavailable")
            super().execute(query, params)

    class RejectReadOnlyConnection(FakeConnection):
        def __init__(self):
            super().__init__()
            self.cursor_instance = RejectReadOnlyCursor(self)

    fake = RejectReadOnlyConnection()
    monkeypatch.setattr(
        "backend.wordpress.connection.mysql.connector.connect",
        lambda **kwargs: fake,
    )

    result = connection.health()

    assert result["success"] is False
    assert result["status"] == "CONNECTION_FAILED"
    assert fake.closed is True
    assert connection.connection is None


def test_table_check_uses_parameterized_schema_queries(monkeypatch):
    set_db_env(monkeypatch)
    config = WordPressConnectionConfig.from_environment(
        "rajeshkhandelwalofficial",
        "rajeshkhandelwalofficial.com",
        "WORDPRESS",
    )
    connection = WordPressDatabaseConnection(config)
    fake = FakeConnection()
    monkeypatch.setattr(
        "backend.wordpress.connection.mysql.connector.connect",
        lambda **kwargs: fake,
    )

    result = connection.check_wordpress_tables()

    assert result["success"] is True
    assert result["found_tables"] == [
        "wp_options", "wp_posts", "wp_users", "wp_usermeta"
    ]
    assert "%s" in fake.cursor_instance.last_query
    assert fake.cursor_instance.last_params == ("wordpress_db", "wp_usermeta")
    assert fake.cursor_instance.closed is True


def test_connection_failure_does_not_leak_driver_error(monkeypatch):
    set_db_env(monkeypatch)
    config = WordPressConnectionConfig.from_environment(
        "rajeshkhandelwalofficial",
        "rajeshkhandelwalofficial.com",
        "WORDPRESS",
    )
    connection = WordPressDatabaseConnection(config)

    def fail_connect(**kwargs):
        raise RuntimeError("secret host and password should not appear")

    monkeypatch.setattr(
        "backend.wordpress.connection.mysql.connector.connect",
        fail_connect,
    )

    result = connection.health()
    assert result["success"] is False
    assert result["status"] == "CONNECTION_FAILED"
    assert "error_type" in result
    assert "password" not in str(result).lower()
    assert "secret host" not in str(result).lower()


def test_service_requires_wordpress_core_tables_before_connecting(monkeypatch, tmp_path):
    from backend.database.service import DatabaseService
    from backend.wordpress.registry import WordPressRegistry, WordPressSite
    from backend.wordpress.service import WordPressService

    set_db_env(monkeypatch)
    registry = WordPressRegistry(DatabaseService(str(tmp_path / "registry.db")))
    registry.register(WordPressSite(
        site_id="rajeshkhandelwalofficial",
        domain="rajeshkhandelwalofficial.com",
        site_url="https://rajeshkhandelwalofficial.com",
    ))

    class ReachableButNotWordPress:
        def __init__(self, config):
            self.closed = False
        def health(self):
            return {"success": True, "status": "CONNECTED"}
        def check_wordpress_tables(self):
            return {"success": False, "status": "WORDPRESS_TABLES_MISSING",
                    "missing_tables": ["wp_options", "wp_posts"]}
        def disconnect(self):
            self.closed = True

    monkeypatch.setattr("backend.wordpress.service.WordPressDatabaseConnection", ReachableButNotWordPress)
    service = WordPressService(registry)
    result = service.connect_site("rajeshkhandelwalofficial", "WORDPRESS")

    assert result["success"] is False
    assert result["status"] == "WORDPRESS_CORE_TABLES_NOT_VERIFIED"
    assert service.connection_status("rajeshkhandelwalofficial")["database_connected"] is False
    assert registry.get("rajeshkhandelwalofficial").status == "CONNECTION_FAILED"


def test_bootstrap_resets_stale_connected_status(monkeypatch, tmp_path):
    from backend.wordpress.bootstrap import create_wordpress_service
    from backend.wordpress.registry import WordPressRegistry
    from backend.wordpress.sites import WORDPRESS_SITES

    monkeypatch.setenv("SUPREME_DB_PATH", str(tmp_path / "supreme-registry.db"))
    registry = WordPressRegistry()
    for configured_site in WORDPRESS_SITES:
        registry.register(configured_site)
    registry.set_status(WORDPRESS_SITES[0].site_id, "CONNECTED")

    service = create_wordpress_service()
    refreshed = service.get_site(WORDPRESS_SITES[0].site_id)
    assert refreshed is not None
    assert refreshed.status == "REGISTERED"
