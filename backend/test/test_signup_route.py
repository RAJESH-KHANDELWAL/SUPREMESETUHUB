from types import SimpleNamespace

from fastapi.testclient import TestClient


def test_signup_route_is_public_and_accepts_matching_password_confirmation(monkeypatch):
    from backend.api import app as app_module
    from backend.api.global_ecosystem.global_api_ecosystem.user.global_ecosystem.global_user_ecosystem import user as users_module

    monkeypatch.setattr(
        users_module.controller,
        "signup",
        lambda **kwargs: SimpleNamespace(
            to_dict=lambda: {
                "user_id": "USR-TEST",
                "username": "USR_TEST",
                "full_name": kwargs["full_name"],
                "email": kwargs["email"],
            }
        ),
    )

    with TestClient(app_module.app) as client:
        response = client.post(
            "/users/signup",
            json={
                "full_name": "Test User",
                "email": "test@gmail.com",
                "password": "ExamplePassword123",
                "confirm_password": "ExamplePassword123",
            },
        )

    assert response.status_code == 201
    assert response.json()["data"]["username"] == "USR_TEST"


def test_user_update_keeps_identifiers_out_of_normal_profile_changes(monkeypatch):
    from fastapi import FastAPI

    from backend.api.global_ecosystem.global_api_ecosystem.user.global_ecosystem.global_user_ecosystem import user as users_module

    def update(**fields):
        assert "username" not in fields and "email" not in fields
        return SimpleNamespace(to_dict=lambda: {
            "user_id": fields["user_id"],
            "full_name": fields["full_name"],
        })

    monkeypatch.setattr(users_module.controller, "update", update)
    app = FastAPI()
    app.include_router(users_module.router)
    with TestClient(app) as client:
        result = client.put("/users/USR-TEST", json={"full_name": "Updated Name"})

    assert result.status_code == 200
    assert result.json()["data"] == {"user_id": "USR-TEST", "full_name": "Updated Name"}
