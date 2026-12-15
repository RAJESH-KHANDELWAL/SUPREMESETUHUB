"""Regression tests for Global API facade/package name collisions."""

from fastapi import FastAPI

from backend.api.global_ecosystem.global_api_ecosystem import (
    global_ai_api_ecosystem,
    global_app_api_ecosystem,
    global_cloud_api_ecosystem,
    global_database_api_ecosystem,
    global_server_api_ecosystem,
)
from backend.api.global_api_ecosystem_routes import router as global_api_router


def test_global_api_child_facades_expose_package_routers():
    facades = (
        global_ai_api_ecosystem,
        global_app_api_ecosystem,
        global_cloud_api_ecosystem,
        global_database_api_ecosystem,
        global_server_api_ecosystem,
    )

    for facade in facades:
        assert hasattr(facade, "router")
        assert facade.router.routes


def test_global_api_parent_router_mounts_child_routes():
    app = FastAPI()
    app.include_router(global_api_router)
    paths = {route.path for route in app.routes}

    expected_paths = {
        "/api/v1/global-api-ecosystem/ai/status",
        "/api/v1/global-api-ecosystem/app/status",
        "/api/v1/global-api-ecosystem/cloud/status",
        "/api/v1/global-api-ecosystem/database/status",
        "/api/v1/global-api-ecosystem/global/server/status",
    }

    assert expected_paths <= paths
