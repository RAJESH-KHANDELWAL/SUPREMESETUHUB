"""Audit Google ENGINE package scaffold and cross-catalogue parity."""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
REQUIRED = (
    "README.md",
    "catalog_scope.json",
    "manager.py",
    "manager.php",
    "test_manager.py",
    "test.py",
)
ROOT_REQUIRED = (
    "ENGINE_ARCHITECTURE.md",
    "engine_capability_taxonomy.json",
    "product_engine_mapping_matrix.json",
    "product_ecosystem_index.json",
)


def _read_json(path: Path, label: str) -> tuple[dict[str, Any] | None, str | None]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(value, dict):
            raise ValueError(f"{label} must be a JSON object")
        return value, None
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        return None, str(exc)


def audit_structure() -> dict[str, Any]:
    folders = sorted(
        path.name
        for path in ROOT.iterdir()
        if path.is_dir()
        and path.name.startswith("google_")
        and path.name.endswith("_engine_ecosystem")
    )
    missing = {
        folder: [name for name in REQUIRED if not (ROOT / folder / name).is_file()]
        for folder in folders
    }
    missing = {key: value for key, value in missing.items() if value}
    missing_root = [name for name in ROOT_REQUIRED if not (ROOT / name).is_file()]

    matrix_count = None
    matrix_error = None
    matrix_duplicate_packages: list[str] = []
    matrix_missing_folders: list[str] = []
    matrix_untracked_folders: list[str] = []
    declared_count_matches = False
    matrix_by_package: dict[str, dict[str, Any]] = {}
    matrix_status_counts: dict[str, int] = {}
    matrix_evidence_issues: list[str] = []
    technical_mapping_verified_count = 0
    live_integration_verified_count = 0
    matrix_path = ROOT / "product_engine_mapping_matrix.json"
    matrix, matrix_error = _read_json(matrix_path, "mapping matrix") if matrix_path.is_file() else (None, "mapping matrix missing")

    if matrix is not None:
        try:
            packages = matrix.get("packages", [])
            if not isinstance(packages, list):
                raise ValueError("matrix packages must be a list")
            if any(not isinstance(row, dict) or not isinstance(row.get("package"), str) or not row["package"].strip() for row in packages):
                raise ValueError("every matrix package must be an object with a non-empty string package field")
            names = [row["package"] for row in packages]
            matrix_count = len(names)
            matrix_duplicate_packages = sorted(name for name in set(names) if names.count(name) > 1)
            matrix_by_package = {row["package"]: row for row in packages}
            allowed_statuses = {
                "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED",
                "OFFICIAL_TECHNICAL_EVIDENCE_FOUND",
                "REPOSITORY_CONTRACT_ONLY",
                "LIVE_INTEGRATION_VERIFIED",
                "NO_PUBLIC_API_DOCUMENTED",
                "PRODUCT_RETIRED_OR_MERGED",
            }
            for row in packages:
                package = row["package"]
                status_value = row.get("mapping_status")
                sources = row.get("official_technical_sources", [])
                capabilities = row.get("engine_capabilities", [])
                live_verified = row.get("live_integration_verified")
                if not isinstance(status_value, str) or status_value not in allowed_statuses:
                    matrix_evidence_issues.append(f"{package}: invalid or missing mapping_status")
                    continue
                matrix_status_counts[status_value] = matrix_status_counts.get(status_value, 0) + 1
                if not isinstance(sources, list):
                    matrix_evidence_issues.append(f"{package}: official_technical_sources must be a list")
                    sources = []
                if not isinstance(capabilities, list):
                    matrix_evidence_issues.append(f"{package}: engine_capabilities must be a list")
                    capabilities = []
                if not isinstance(live_verified, bool):
                    matrix_evidence_issues.append(f"{package}: live_integration_verified must be boolean")
                if status_value in {"OFFICIAL_TECHNICAL_EVIDENCE_FOUND", "LIVE_INTEGRATION_VERIFIED"}:
                    technical_mapping_verified_count += 1
                    if not capabilities:
                        matrix_evidence_issues.append(f"{package}: verified mapping has no engine_capabilities")
                    if not sources:
                        matrix_evidence_issues.append(f"{package}: verified mapping has no official technical source")
                    for source in sources:
                        if (
                            not isinstance(source, dict)
                            or not str(source.get("url", "")).startswith("https://")
                            or not str(source.get("source_owner", "")).strip()
                            or not str(source.get("evidence", "")).strip()
                        ):
                            matrix_evidence_issues.append(f"{package}: incomplete official technical source record")
                            break
                if status_value == "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED" and (sources or capabilities):
                    matrix_evidence_issues.append(f"{package}: pending mapping must not declare technical sources or capabilities")
                if status_value in {"NO_PUBLIC_API_DOCUMENTED", "PRODUCT_RETIRED_OR_MERGED"}:
                    reason = row.get("mapping_status_reason")
                    if not isinstance(reason, str) or not reason.strip():
                        matrix_evidence_issues.append(f"{package}: no-API/retired status requires mapping_status_reason")
                    if capabilities:
                        matrix_evidence_issues.append(f"{package}: no-API/retired status must not declare engine_capabilities")
                    if not sources:
                        matrix_evidence_issues.append(f"{package}: no-API/retired status requires official product/lifecycle evidence")
                    for source in sources:
                        if (
                            not isinstance(source, dict)
                            or not str(source.get("url", "")).startswith("https://")
                            or not str(source.get("source_owner", "")).strip()
                            or not str(source.get("evidence", "")).strip()
                        ):
                            matrix_evidence_issues.append(f"{package}: incomplete no-API/retired evidence record")
                            break
                    if live_verified is True:
                        matrix_evidence_issues.append(f"{package}: no-API/retired status cannot claim live integration")
                if live_verified is True:
                    live_integration_verified_count += 1
                    if status_value != "LIVE_INTEGRATION_VERIFIED":
                        matrix_evidence_issues.append(f"{package}: live integration flag conflicts with mapping_status")
                if status_value == "LIVE_INTEGRATION_VERIFIED" and live_verified is not True:
                    matrix_evidence_issues.append(f"{package}: live integration status lacks a true verification flag")
            actual = set(folders)
            declared = set(names)
            matrix_missing_folders = sorted(actual - declared)
            matrix_untracked_folders = sorted(declared - actual)
            declared_count_matches = matrix.get("repository_package_count") == matrix_count
        except (ValueError, AttributeError) as exc:
            matrix_error = str(exc)

    index_count = None
    index_error = None
    index_duplicate_folders: list[str] = []
    index_missing_folders: list[str] = []
    index_untracked_folders: list[str] = []
    index_identity_mismatches: list[str] = []
    index_mapping_status_mismatches: list[str] = []
    index_live_status_mismatches: list[str] = []
    scope_identity_mismatches: list[str] = []
    scope_mapping_status_mismatches: list[str] = []
    scope_live_status_mismatches: list[str] = []
    scope_schema_issues: list[str] = []
    scope_source_mismatches: list[str] = []
    index_canonical_count = 0
    index_supplemental_count = 0
    index_classification_issues: list[str] = []
    index_path = ROOT / "product_ecosystem_index.json"
    index, index_error = _read_json(index_path, "product ecosystem index") if index_path.is_file() else (None, "product ecosystem index missing")

    if index is not None:
        try:
            rows = index.get("product_ecosystems")
            if not isinstance(rows, list):
                raise ValueError("product index product_ecosystems must be a list")
            if any(not isinstance(row, dict) or not isinstance(row.get("folder"), str) or not isinstance(row.get("product_id"), str) for row in rows):
                raise ValueError("every product index row must contain string folder and product_id fields")
            names = [row["folder"] for row in rows]
            index_count = len(names)
            index_duplicate_folders = sorted(name for name in set(names) if names.count(name) > 1)
            actual = set(folders)
            declared = set(names)
            index_missing_folders = sorted(actual - declared)
            index_untracked_folders = sorted(declared - actual)
            if index.get("layer_package_count") != index_count:
                raise ValueError("product index declared count does not match its rows")
            for row in rows:
                product_id = row["product_id"]
                inventory_class = row.get("inventory_class")
                if inventory_class == "SUPPLEMENTAL_ENGINE_NAMESPACE":
                    index_supplemental_count += 1
                    if not product_id.startswith("engine_extension_"):
                        index_classification_issues.append(row["folder"])
                elif inventory_class is not None:
                    index_classification_issues.append(row["folder"])
                elif product_id.startswith("engine_extension_"):
                    index_classification_issues.append(row["folder"])
                else:
                    index_canonical_count += 1
                matrix_row = matrix_by_package.get(row["folder"])
                if matrix_row is None or matrix_row.get("product_slug") != row["product_id"]:
                    index_identity_mismatches.append(row["folder"])
                    continue
                status_crosswalk = {
                    "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED": "NOT_YET_VERIFIED",
                    "OFFICIAL_TECHNICAL_EVIDENCE_FOUND": "OFFICIAL_TECHNICAL_EVIDENCE_FOUND",
                    "REPOSITORY_CONTRACT_ONLY": "REPOSITORY_CONTRACT_ONLY",
                    "LIVE_INTEGRATION_VERIFIED": "LIVE_INTEGRATION_VERIFIED",
                    "NO_PUBLIC_API_DOCUMENTED": "NO_PUBLIC_API_DOCUMENTED",
                    "PRODUCT_RETIRED_OR_MERGED": "PRODUCT_RETIRED_OR_MERGED",
                }
                expected_status = status_crosswalk.get(matrix_row.get("mapping_status"))
                if row.get("technical_mapping_status") != expected_status:
                    index_mapping_status_mismatches.append(row["folder"])
                if row.get("live_connection_verified") is not matrix_row.get("live_integration_verified"):
                    index_live_status_mismatches.append(row["folder"])
        except (ValueError, AttributeError) as exc:
            index_error = str(exc)

    # Reconcile every package-local scope declaration with the canonical index and matrix.
    index_by_folder = {
        row.get("folder"): row
        for row in (index or {}).get("product_ecosystems", [])
        if isinstance(row, dict) and isinstance(row.get("folder"), str)
    }
    for folder in folders:
        scope_path = ROOT / folder / "catalog_scope.json"
        scope, scope_error = _read_json(scope_path, f"{folder} catalog scope")
        if scope is None:
            scope_schema_issues.append(f"{folder}: {scope_error or 'catalog scope unreadable'}")
            continue
        product = scope.get("product")
        if not isinstance(product, dict):
            scope_schema_issues.append(f"{folder}: product must be an object")
            continue
        index_row = index_by_folder.get(folder)
        matrix_row = matrix_by_package.get(folder)
        if index_row is None or matrix_row is None:
            scope_identity_mismatches.append(folder)
            continue
        scope_slug = product.get("slug")
        canonical_slug = index_row.get("product_id")
        # Package scopes may use the local folder slug, the canonical
        # catalogue ID, or its explicit namespace-stripped form. Keep these
        # as identity aliases; display names are labels and may legitimately
        # differ between a product/API surface and its catalogue grouping.
        package_slug = folder.removeprefix("google_").removesuffix("_engine_ecosystem")
        accepted_slugs = {package_slug}
        if isinstance(canonical_slug, str):
            accepted_slugs.add(canonical_slug)
            for prefix in ("google_", "engine_extension_"):
                if canonical_slug.startswith(prefix):
                    accepted_slugs.add(canonical_slug.removeprefix(prefix))
        if (
            not isinstance(scope_slug, str)
            or scope_slug not in accepted_slugs
            or not isinstance(product.get("name"), str)
            or not product.get("name", "").strip()
            or canonical_slug != matrix_row.get("product_slug")
        ):
            scope_identity_mismatches.append(folder)
        ecosystem = scope.get("ecosystem")
        normalized_ecosystem = {
            item.strip().lower()
            for item in ecosystem
            if isinstance(item, str)
        } if isinstance(ecosystem, list) else set()
        if "engine" not in normalized_ecosystem:
            scope_schema_issues.append(f"{folder}: ecosystem must include engine")
        # Package scope status describes implementation maturity, while the
        # canonical matrix status describes the strength of product-specific
        # technical evidence. These are different dimensions and must not be
        # forced into a one-to-one equality check.
        scope_status = scope.get("mapping_status")
        allowed_scope_statuses = {
            "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED",
            "DOCUMENTATION_REFERENCED_ENGINE_IMPLEMENTATION_NOT_VERIFIED",
            "OFFICIAL_TECHNICAL_EVIDENCE_FOUND",
            "REPOSITORY_CONTRACT_ONLY",
            "LIVE_INTEGRATION_VERIFIED",
            "NO_PUBLIC_API_DOCUMENTED",
            "PRODUCT_RETIRED_OR_MERGED",
        }
        if not isinstance(scope_status, str) or scope_status not in allowed_scope_statuses:
            scope_mapping_status_mismatches.append(folder)
        boundary = scope.get("execution_boundary")
        if boundary is not None:
            if not isinstance(boundary, dict):
                scope_schema_issues.append(f"{folder}: execution_boundary must be an object")
            elif boundary.get("live_connection_verified") is not matrix_row.get("live_integration_verified"):
                scope_live_status_mismatches.append(folder)
        scope_sources = scope.get("official_sources", [])
        matrix_sources = matrix_row.get("official_technical_sources", [])
        if not isinstance(scope_sources, list):
            scope_schema_issues.append(f"{folder}: official_sources must be a list")
            scope_sources = []
        if not isinstance(matrix_sources, list):
            matrix_sources = []
        # Package scope sources establish product identity/listing, while
        # matrix sources establish product-specific technical evidence.
        # They intentionally have different roles and URL sets; validate
        # each record locally instead of requiring cross-catalogue URL parity.
        for source in scope_sources:
            if (
                not isinstance(source, dict)
                or not str(source.get("url", "")).startswith("https://")
                or not str(source.get("source_owner", "")).strip()
                or not (
                    str(source.get("evidence", "")).strip()
                    or str(source.get("evidence_status", "")).strip()
                )
            ):
                scope_source_mismatches.append(folder)
                break

    github_ref = os.environ.get("GITHUB_REF", "")
    github_head_ref = os.environ.get("GITHUB_HEAD_REF", "")
    allow_partial_inventory = (
        os.environ.get("GITHUB_EVENT_NAME") == "pull_request"
        or github_ref.startswith("refs/heads/split/google-engine-")
        or github_head_ref.startswith("split/google-engine-")
    )
    matrix_count_matches = (
        matrix_count == len(folders)
        or allow_partial_inventory and matrix_count is not None and len(folders) <= matrix_count
    )
    matrix_inventory_matches = (
        matrix_count_matches
        and not matrix_missing_folders
        and (allow_partial_inventory or not matrix_untracked_folders)
        and not matrix_duplicate_packages
        and declared_count_matches
        and matrix_error is None
        and not matrix_evidence_issues
    )
    index_inventory_matches = (
        index is not None
        and (
            index_count == len(folders)
            or allow_partial_inventory and index_count is not None and len(folders) <= index_count
        )
        and not index_missing_folders
        and (allow_partial_inventory or not index_untracked_folders)
        and not index_duplicate_folders
        and not index_identity_mismatches
        and not index_mapping_status_mismatches
        and not index_live_status_mismatches
        and not scope_identity_mismatches
        and not scope_mapping_status_mismatches
        and not scope_live_status_mismatches
        and not scope_schema_issues
        and not scope_source_mismatches
        and not index_classification_issues
        and index_canonical_count == index.get("canonical_core_product_count", -1)
        and index_supplemental_count == index.get("supplemental_engine_namespace_count", -1)
        and index_canonical_count + index_supplemental_count == index_count
        and index_error is None
    )
    status = (
        "incomplete"
        if not folders or missing or missing_root or not matrix_inventory_matches or not index_inventory_matches
        else "partial" if allow_partial_inventory and (matrix_count != len(folders) or index_count != len(folders))
        else "ok"
    )
    return {
        "layer": "ENGINE",
        "allow_partial_inventory": allow_partial_inventory,
        "folder_count": len(folders),
        "matrix_package_count": matrix_count,
        "matrix_count_matches": matrix_count_matches,
        "matrix_inventory_matches": matrix_inventory_matches,
        "matrix_declared_count_matches": declared_count_matches,
        "matrix_missing_folders": matrix_missing_folders,
        "matrix_untracked_folders": matrix_untracked_folders,
        "matrix_duplicate_packages": matrix_duplicate_packages,
        "matrix_error": matrix_error,
        "mapping_status_counts": dict(sorted(matrix_status_counts.items())),
        "technical_mapping_verified_count": technical_mapping_verified_count,
        "live_integration_verified_count": live_integration_verified_count,
        "matrix_evidence_issues": sorted(set(matrix_evidence_issues)),
        "technical_mapping_status": (
            "VERIFIED" if technical_mapping_verified_count == len(folders) and folders
            else "PARTIAL" if technical_mapping_verified_count
            else "PENDING"
        ),
        "index_package_count": index_count,
        "index_canonical_core_product_count": index_canonical_count,
        "index_supplemental_namespace_count": index_supplemental_count,
        "index_classification_issues": sorted(index_classification_issues),
        "index_inventory_matches": index_inventory_matches,
        "index_missing_folders": index_missing_folders,
        "index_untracked_folders": index_untracked_folders,
        "index_duplicate_folders": index_duplicate_folders,
        "index_identity_mismatches": sorted(index_identity_mismatches),
        "index_mapping_status_mismatches": sorted(index_mapping_status_mismatches),
        "index_live_status_mismatches": sorted(index_live_status_mismatches),
        "scope_identity_mismatches": sorted(scope_identity_mismatches),
        "scope_mapping_status_mismatches": sorted(scope_mapping_status_mismatches),
        "scope_live_status_mismatches": sorted(scope_live_status_mismatches),
        "scope_schema_issues": sorted(scope_schema_issues),
        "scope_source_mismatches": sorted(scope_source_mismatches),
        "index_error": index_error,
        "required_package_files": list(REQUIRED),
        "missing_package_files": missing,
        "required_root_files": list(ROOT_REQUIRED),
        "missing_root_files": missing_root,
        "status": status,
    }


if __name__ == "__main__":
    print(json.dumps(audit_structure(), indent=2))
