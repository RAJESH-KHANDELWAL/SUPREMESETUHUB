"""Read-only manager for the canonical YOUTAG business and its two app channels.

This module manages repository registry files only. It does not call YOUTAG,
create accounts, validate provider attribution, or calculate commissions.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
OWNER_PROFILE_PATH = ROOT / "owner_profile.json"
TEAM_REGISTRY_PATH = ROOT / "team" / "team_members.json"

APP_REGISTRY: dict[str, dict[str, str]] = {
    "wellness_business": {
        "app_id": "YOUTAG-WELLNESS-APP",
        "name": "YOUTAG Wellness Business App",
        "package_id": "com.youtagindia.business",
        "directory": "youtag_wellness_app",
    },
    "recharge_bill_payment": {
        "app_id": "YOUTAG-RECHARGES-APP",
        "name": "YOUTAG Recharge & Bill Payment App",
        "package_id": "app.youtagindia.com",
        "directory": "youtag_recharges_app",
    },
}


def _load_json(path: Path) -> dict[str, Any]:
    """Load one JSON registry and require an object at its root."""
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, dict):
        raise ValueError(f"Expected a JSON object in {path}")
    return data


def get_owner_profile() -> dict[str, Any]:
    """Return the canonical owner profile."""
    return _load_json(OWNER_PROFILE_PATH)


def get_team_members() -> list[dict[str, Any]]:
    """Return the single canonical team roster."""
    data = _load_json(TEAM_REGISTRY_PATH)
    members = data.get("members")
    if not isinstance(members, list):
        raise ValueError("The team registry must contain a members list")
    return members


def get_app_config(app_key: str) -> dict[str, str]:
    """Return metadata for one supported YOUTAG app channel."""
    try:
        return dict(APP_REGISTRY[app_key])
    except KeyError as exc:
        raise KeyError(f"Unknown YOUTAG app key: {app_key}") from exc


def get_referral_link(member_id: str, app_key: str) -> str:
    """Return a stored generated link; never construct or verify links here."""
    member = next(
        (item for item in get_team_members() if str(item.get("member_id")) == str(member_id)),
        None,
    )
    if member is None:
        raise KeyError(f"Unknown YOUTAG member ID: {member_id}")

    links = member.get("referral_links", {})
    link = links.get(app_key) if isinstance(links, dict) else None
    if not isinstance(link, str) or not link:
        raise KeyError(f"No stored {app_key} referral link for member {member_id}")
    return link


def validate_registry() -> list[str]:
    """Return structural/data-integrity issues; an empty list means checks pass."""
    errors: list[str] = []
    try:
        owner = get_owner_profile()
        members = get_team_members()
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        return [str(exc)]

    if not owner.get("member_id"):
        errors.append("Owner profile is missing member_id")

    member_ids = [str(member.get("member_id", "")) for member in members]
    if any(not member_id for member_id in member_ids):
        errors.append("A team member is missing member_id")
    if len(member_ids) != len(set(member_ids)):
        errors.append("Duplicate member IDs found in the team registry")

    for app_key, app in APP_REGISTRY.items():
        if app_key not in owner.get("referral_links", {}):
            errors.append(f"Owner profile is missing {app_key} referral link")
        for member in members:
            link = member.get("referral_links", {})
            if not isinstance(link, dict) or not link.get(app_key):
                errors.append(
                    f"Member {member.get('member_id')} is missing {app_key} referral link"
                )
                continue
            expected = f"details?id={app['package_id']}&"
            if expected not in link[app_key]:
                errors.append(
                    f"Member {member.get('member_id')} has an unexpected {app_key} package ID"
                )

    return errors


__all__ = [
    "APP_REGISTRY",
    "get_app_config",
    "get_owner_profile",
    "get_referral_link",
    "get_team_members",
    "validate_registry",
]
