"""Scaffold all Google directory-listed products as independent Core packages.

Run from repository root:
    python backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/scaffold_google_official_products.py

Each product gets README.md, product_manifest.json, manager.py and manager.php.
This creates metadata-only Core managers; it does not connect to Google services.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[5]
SOURCE_INDEX = REPO_ROOT / "backend/global_ecosystem/google_ecosystem/google_official_data/google_products_folder_index.json"
OUTPUT_ROOT = Path(__file__).resolve().parent


def class_name(display_name: str) -> str:
    words = re.findall(r"[A-Za-z0-9]+", display_name)
    if words and words[0].lower() == "google":
        words = words[1:]
    return "Google" + "".join(word[:1].upper() + word[1:] for word in words) + "CoreManager"


def core_package_name(slug: str) -> str:
    """Resolve directory slugs to one product folder without repeating the provider."""
    while slug.startswith("google_"):
        slug = slug.removeprefix("google_")
    aliases = {
        "wear_os_by_google": "wear_os",
        "art_and_culture": "arts_and_culture",
        "developers": "for_developers",
        "look_studio": "looker_studio",
    }
    if not re.fullmatch(r"[a-z0-9]+(?:_[a-z0-9]+)*", slug):
        raise ValueError(f"Invalid Google product slug: {slug!r}")
    return f"google_{aliases.get(slug, slug)}_core_ecosystem"


def product_identity(folder: str, directory_slug: str) -> str:
    """Honor stable runtime keys, then preserve the directory identity."""
    for filename in ("ecosystem_manifest.json", "product_manifest.json", "catalog_scope.json"):
        path = OUTPUT_ROOT / folder / filename
        if path.is_file():
            data = json.loads(path.read_text(encoding="utf-8"))
            identifier = data.get("product_id") or data.get("product", {}).get("product_id")
            if identifier:
                return identifier
    return directory_slug


def render_files(product: dict[str, Any]) -> dict[str, str]:
    name = product["display_name"]
    slug = product["folder"]
    package_folder = core_package_name(slug)
    package_id = package_folder.upper().replace("_", "-")
    product_id = product_identity(package_folder, slug)
    cls = class_name(name)
    manifest = {
        "schema_version": 1,
        "provider": "Google",
        "product_id": product_id,
        "core_package_id": package_id,
        "product_name": name,
        "core_package": package_folder,
        "technical_domain": "unclassified_pending_product_research",
        "official_product_directory": "https://about.google/products/",
        "snapshot_date": "2026-12-04",
        "directory_membership": "verified_in_snapshot",
        "profile_status": "pending_product_specific_official_source_verification",
        "core_responsibilities": [
            "identity", "registration", "classification", "capability_metadata",
            "policy_metadata", "lifecycle_metadata", "readiness_metadata"
        ],
        "api_status": "not_assessed",
        "live_connection_verified": False,
        "security_note": (
            "Metadata only. No Google account, user data, OAuth credential, API, "
            "device control, or live service connection is accessed."
        ),
    }
    readme = f"""# {name} — Google Core Package

- Product ID: `{product_id}`
- Core package: `{package_folder}`
- Package ID: `{package_id}`
- Official directory snapshot membership: verified (2026-12-04).
- Detailed product profile: pending product-specific official-source verification.

## Files
- `product_manifest.json`: identity and evidence status.
- `manager.py`: Python Core metadata manager.
- `manager.php`: PHP Core metadata facade.
- `README.md`: package contract and research checklist.

## Core responsibility
Own product identity, registration, domain classification, capability declarations, policy-boundary metadata, lifecycle and readiness metadata.

## Research checklist
Verify purpose, users, capabilities, documented workflows, platforms, India/global availability, languages, launch and change history, plans/eligibility, official APIs/SDKs where documented, integrations, privacy, security, safety and legal requirements.

## Boundaries
No OAuth, API transport, database writes, durable storage, queues, compute provisioning or UI. Directory membership does not prove a public API, entitlement, authorization, universal availability or live connection. Do not infer private Google internals.

Status: `DIRECTORY_LISTED_PROFILE_PENDING`.
"""
    py = f'''"""Metadata-only Google Core manager for {name}."""
import json
from pathlib import Path


class {cls}:
    PRODUCT_NAME = {name!r}
    PRODUCT_ID = {product_id!r}
    PACKAGE_ID = {package_id!r}

    def manifest(self):
        path = Path(__file__).with_name("product_manifest.json")
        return json.loads(path.read_text(encoding="utf-8"))

    def status(self):
        data = self.manifest()
        return {{
            "provider": "Google",
            "product": self.PRODUCT_NAME,
            "product_id": self.PRODUCT_ID,
            "package_id": self.PACKAGE_ID,
            "layer": "CORE",
            "directory_membership": data["directory_membership"],
            "profile_status": data["profile_status"],
            "live_connection_verified": False,
        }}


def get_manager():
    return {cls}()
'''
    php = f'''<?php
declare(strict_types=1);

/** Metadata-only Core manager for {name}; no OAuth or API transport. */
final class {cls}
{{
    public const PRODUCT_NAME = {json.dumps(name)};
    public const PRODUCT_ID = {json.dumps(product_id)};
    public const PACKAGE_ID = {json.dumps(package_id)};

    public static function manifest(): array
    {{
        $raw = file_get_contents(__DIR__ . '/product_manifest.json');
        if ($raw === false) {{
            throw new RuntimeException('Cannot read product_manifest.json');
        }}
        return json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
    }}

    public static function status(): array
    {{
        $data = self::manifest();
        return [
            'provider' => 'Google',
            'product' => self::PRODUCT_NAME,
            'product_id' => self::PRODUCT_ID,
            'package_id' => self::PACKAGE_ID,
            'layer' => 'CORE',
            'directory_membership' => $data['directory_membership'],
            'profile_status' => $data['profile_status'],
            'live_connection_verified' => false,
        ];
    }}
}}
'''
    return {
        "README.md": readme,
        "product_manifest.json": json.dumps(manifest, indent=2) + "\n",
        "manager.py": py,
        "manager.php": php,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="report expected package count without writing")
    args = parser.parse_args()
    index = json.loads(SOURCE_INDEX.read_text(encoding="utf-8"))
    products = index["products"]
    folders = [core_package_name(product["folder"]) for product in products]
    if len(set(folders)) != len(folders):
        raise ValueError("Duplicate canonical Google Core folders in directory index")
    if args.check:
        print(f"Google official directory snapshot products: {len(products)}")
        print(f"Expected Core package folders: {len(products)}")
        print("Existing metadata contracts are preserved.")
        return 0
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    written = 0
    for product in products:
        folder = OUTPUT_ROOT / core_package_name(product["folder"])
        folder.mkdir(parents=True, exist_ok=True)
        for filename, content in render_files(product).items():
            target = folder / filename
            if filename == "product_manifest.json" and any(
                (folder / name).is_file() for name in ("ecosystem_manifest.json", "catalog_scope.json")
            ):
                continue  # An established contract already supplies the metadata.
            if target.exists():
                continue  # Preserve richer, already-maintained product files.
            target.write_text(content, encoding="utf-8")
            written += 1
    print(f"Checked {len(products)} official directory entries; created missing package files only ({written} files) at {OUTPUT_ROOT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
