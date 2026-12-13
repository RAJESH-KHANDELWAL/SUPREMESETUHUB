"""Validated catalog service for GOOGLE_STORAGE_ECOSYSTEM; never performs provider I/O."""
import json
import re
from pathlib import Path
from typing import Any

from .ecosystem_config import ECOSYSTEM_ID, get_config

PACKAGE_DIR = Path(__file__).resolve().parent
TAXONOMY_PATH = PACKAGE_DIR / "taxonomy" / "google_storage_taxonomy.json"
INDEX_PATH = PACKAGE_DIR / "category_index.json"
SUPPLEMENTAL_PATH = PACKAGE_DIR / "supplemental_storage_namespaces.json"
MANIFEST_PATH = PACKAGE_DIR / "ecosystem_manifest.json"
SCHEMA_PATH = PACKAGE_DIR / "schemas" / "manifest.schema.json"
ROOT_PATH = "backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/"


class EcosystemService:
    ecosystem_id = ECOSYSTEM_ID
    provider = "GOOGLE"

    def __init__(self, config: dict | None = None) -> None:
        self.config = dict(config or get_config())

    @staticmethod
    def _read_json(path: Path) -> dict[str, Any]:
        with path.open("r", encoding="utf-8") as handle:
            value = json.load(handle)
        if not isinstance(value, dict):
            raise ValueError(f"{path.name} must contain a JSON object")
        return value

    def validate_catalog(self) -> dict[str, Any]:
        """Validate canonical taxonomy and all supplemental package folders/scaffolds."""
        try:
            taxonomy = self._read_json(TAXONOMY_PATH)
            index = self._read_json(INDEX_PATH)
            supplemental = self._read_json(SUPPLEMENTAL_PATH)
            manifest = self._read_json(MANIFEST_PATH)
            schema = self._read_json(SCHEMA_PATH)

            taxonomy_rows = [
                {"category": category, "group": group["group"]}
                for group in taxonomy.get("groups", [])
                for category in group.get("categories", [])
            ]
            folders = index.get("folders", [])
            taxonomy_categories = [row["category"] for row in taxonomy_rows]
            indexed_categories = [row.get("category") for row in folders]
            taxonomy_group_map = {row["category"]: row["group"] for row in taxonomy_rows}
            taxonomy_group_ids = [group.get("group") for group in taxonomy.get("groups", [])]
            folder_names = [row.get("folder") for row in folders]
            missing_category_directories = sorted(
                str(folder) for folder in folder_names
                if not isinstance(folder, str) or not (PACKAGE_DIR / folder).is_dir()
            )
            supplemental_rows = supplemental.get("folders", [])
            supplemental_names = [
                row.get("folder") if isinstance(row, dict) else None
                for row in supplemental_rows
            ]
            actual_folder_names = sorted(
                path.name for path in PACKAGE_DIR.iterdir()
                if path.is_dir()
                and path.name.startswith("google_")
                and path.name.endswith("_storage_ecosystem")
                and path.name != "google_provider_storage_ecosystem"
            )
            # Ignore transient Python/tool caches created by CI and local test runs.
            # They are runtime artifacts, not part of the committed package inventory.
            ignored_runtime_directories = {
                "__pycache__",
                ".pytest_cache",
                ".mypy_cache",
                ".ruff_cache",
            }
            actual_top_level_directories = sorted(
                path.name for path in PACKAGE_DIR.iterdir()
                if path.is_dir() and path.name not in ignored_runtime_directories
            )
            runtime_artifact_directories = sorted(
                path.name for path in PACKAGE_DIR.iterdir()
                if path.is_dir() and path.name in ignored_runtime_directories
            )
            root_support_directories_raw = manifest.get("root_support_directories", [])
            root_support_directory_list_valid = (
                isinstance(root_support_directories_raw, list)
                and all(
                    isinstance(name, str)
                    and name not in {"", ".", ".."}
                    and "/" not in name
                    and chr(92) not in name
                    for name in root_support_directories_raw
                )
                and len(set(root_support_directories_raw)) == len(root_support_directories_raw)
            )
            root_support_directories = (
                root_support_directories_raw if root_support_directory_list_valid else []
            )
            required_scaffold = supplemental.get("required_scaffold_files", [])
            missing_supplemental_folders = sorted(
                str(name) for name in supplemental_names
                if not isinstance(name, str) or not (PACKAGE_DIR / name).is_dir()
            )
            missing_supplemental_scaffolds: list[str] = []
            if isinstance(required_scaffold, list):
                for row in supplemental_rows:
                    folder = row.get("folder") if isinstance(row, dict) else None
                    if not isinstance(folder, str) or not re.fullmatch(r"google_[a-z0-9_]+_storage_ecosystem", folder):
                        missing_supplemental_scaffolds.append(f"{folder}/[invalid-folder]")
                        continue
                    for filename in required_scaffold:
                        if (
                            not isinstance(filename, str)
                            or filename in {"", ".", ".."}
                            or "/" in filename
                            or "\\" in filename
                            or not (PACKAGE_DIR / folder / filename).is_file()
                        ):
                            missing_supplemental_scaffolds.append(f"{folder}/{filename}")
            else:
                missing_supplemental_scaffolds.append("[invalid-required-scaffold-list]")
            expected_folder_names = set(folder_names) | set(supplemental_names)
            expected_top_level_directories = expected_folder_names | set(root_support_directories)
            missing_root_support_directories = sorted(
                name for name in root_support_directories
                if not (PACKAGE_DIR / name).is_dir()
            )

            checks = {
                "taxonomy_identity": taxonomy.get("ecosystem_id") == ECOSYSTEM_ID,
                "index_identity": index.get("ecosystem_id") == ECOSYSTEM_ID,
                "manifest_identity": manifest.get("ecosystem_id") == ECOSYSTEM_ID,
                "schema_identity": schema.get("properties", {}).get("ecosystem_id", {}).get("const") == ECOSYSTEM_ID,
                "taxonomy_index_category_match": sorted(taxonomy_categories) == sorted(indexed_categories),
                "no_duplicate_taxonomy_categories": len(set(taxonomy_categories)) == len(taxonomy_categories),
                "no_duplicate_taxonomy_groups": len(set(taxonomy_group_ids)) == len(taxonomy_group_ids),
                "category_count_matches": index.get("category_folder_count") == len(folders) == len(taxonomy_categories),
                "no_duplicate_categories": len(set(indexed_categories)) == len(indexed_categories),
                "no_duplicate_folders": len(set(folder_names)) == len(folder_names),
                "group_mapping_matches": all(taxonomy_group_map.get(row.get("category")) == row.get("group") for row in folders),
                "folder_naming_matches": all(row.get("folder") == f"google_{str(row.get('category', '')).lower()}_storage_ecosystem" for row in folders),
                "paths_match_folder_names": all(row.get("path") == ROOT_PATH + str(row.get("folder", "")) + "/" for row in folders),
                "category_directories_exist": not missing_category_directories,
                "supplemental_identity": supplemental.get("ecosystem_id") == ECOSYSTEM_ID,
                "supplemental_classification_identity": supplemental.get("classification") == "SUPPLEMENTAL_REPOSITORY_NAMESPACES",
                "supplemental_canonical_count_matches": supplemental.get("canonical_taxonomy_index_count") == len(folders),
                "manifest_supplemental_index_matches": manifest.get("supplemental_index_file") == SUPPLEMENTAL_PATH.name,
                "manifest_supplemental_count_matches": manifest.get("supplemental_folder_count") == len(supplemental_rows),
                "manifest_actual_folder_count_matches": manifest.get("actual_package_folder_count") == len(actual_folder_names),
                "manifest_top_level_directory_count_matches": manifest.get("actual_top_level_directory_count") == len(actual_top_level_directories),
                "manifest_root_support_directory_count_matches": manifest.get("root_support_directory_count") == len(root_support_directories),
                "root_support_directory_list_valid": root_support_directory_list_valid,
                "root_support_directories_exist": not missing_root_support_directories,
                "root_support_directories_disjoint_from_namespaces": not (set(root_support_directories) & expected_folder_names),
                "root_top_level_directory_inventory_matches": set(actual_top_level_directories) == expected_top_level_directories,
                "canonical_folders_exist": set(folder_names).issubset(set(actual_folder_names)),
                "no_duplicate_supplemental_folders": len(set(supplemental_names)) == len(supplemental_names),
                "supplemental_folders_disjoint": not (set(folder_names) & set(supplemental_names)),
                "supplemental_classification_valid": all(
                    isinstance(row, dict)
                    and row.get("classification") == "SUPPLEMENTAL_REPOSITORY_NAMESPACE"
                    and row.get("canonical_category") is False
                    and row.get("official_product_verified") is False
                    and row.get("technical_mapping_status") == "REPOSITORY_CONTRACT_ONLY"
                    for row in supplemental_rows
                ),
                "supplemental_paths_match_folder_names": all(
                    isinstance(row, dict)
                    and row.get("path") == ROOT_PATH + str(row.get("folder", "")) + "/"
                    for row in supplemental_rows
                ),
                "supplemental_count_matches": supplemental.get("supplemental_folder_count") == len(supplemental_rows),
                "supplemental_folders_exist": not missing_supplemental_folders,
                "supplemental_scaffolds_complete": not missing_supplemental_scaffolds,
                "actual_folder_inventory_matches": set(actual_folder_names) == expected_folder_names,
                "taxonomy_only": manifest.get("taxonomy_only") is True,
                "storage_operations_disabled": manifest.get("storage_operations_enabled") is False,
                "external_connection_unconfigured": manifest.get("external_connection_state") == "NOT_CONFIGURED",
            }
            return {
                "valid": all(checks.values()),
                "checks": checks,
                "taxonomy_group_count": len(taxonomy.get("groups", [])),
                "taxonomy_category_count": len(taxonomy_categories),
                "indexed_folder_count": len(folders),
                "unique_folder_count": len(set(folder_names)),
                "missing_category_directories": missing_category_directories,
                "supplemental_folder_count": len(supplemental_rows),
                "actual_folder_count": len(actual_folder_names),
                "unique_actual_folder_count": len(set(actual_folder_names)),
                "actual_top_level_directory_count": len(actual_top_level_directories),
                "root_support_directory_count": len(root_support_directories),
                "missing_root_support_directories": missing_root_support_directories,
                "unclassified_top_level_directories": sorted(set(actual_top_level_directories) - expected_top_level_directories),
                "missing_supplemental_folders": missing_supplemental_folders,
                "missing_supplemental_scaffolds": missing_supplemental_scaffolds,
                "unclassified_actual_folders": sorted(set(actual_folder_names) - expected_folder_names),
                "duplicate_categories": sorted({x for x in indexed_categories if indexed_categories.count(x) > 1}),
                "duplicate_folders": sorted({x for x in folder_names if folder_names.count(x) > 1}),
            }
        except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
            return {
                "valid": False,
                "checks": {"catalog_files_readable": False},
                "error": str(exc),
                "taxonomy_group_count": 0,
                "taxonomy_category_count": 0,
                "indexed_folder_count": 0,
                "unique_folder_count": 0,
                "missing_category_directories": [],
                "supplemental_folder_count": 0,
                "actual_folder_count": 0,
                "unique_actual_folder_count": 0,
                "actual_top_level_directory_count": 0,
                "root_support_directory_count": 0,
                "missing_root_support_directories": [],
                "unclassified_top_level_directories": [],
                "missing_supplemental_folders": [],
                "missing_supplemental_scaffolds": [],
                "unclassified_actual_folders": [],
            }

    def describe(self) -> dict[str, Any]:
        validation = self.validate_catalog()
        return {
            "ecosystem_id": self.ecosystem_id,
            "provider": self.provider,
            "package_type": "STORAGE_TAXONOMY_AND_METADATA_FOUNDATION",
            "category_count": validation["taxonomy_category_count"],
            "indexed_folder_count": validation["indexed_folder_count"],
            "supplemental_folder_count": validation["supplemental_folder_count"],
            "actual_folder_count": validation["actual_folder_count"],
            "unique_actual_folder_count": validation["unique_actual_folder_count"],
            "actual_top_level_directory_count": validation["actual_top_level_directory_count"],
            "root_support_directory_count": validation["root_support_directory_count"],
            "unique_folder_count": validation["unique_folder_count"],
            "catalog_validation": "VALID" if validation["valid"] else "INVALID",
            "taxonomy_only": True,
            "implementation_state": "TAXONOMY_AND_CATALOG_FOUNDATION",
            "connection_state": "NOT_CONFIGURED",
            "provider_product_verification_required": True,
            "storage_operations_enabled": False,
        }

    def health(self) -> dict[str, Any]:
        validation = self.validate_catalog()
        return {
            "success": validation["valid"],
            "status": "CATALOG_READY" if validation["valid"] else "CATALOG_INCONSISTENT",
            "external_connection_verified": False,
            "category_index_consistent": validation["valid"],
            "catalog_validation": validation,
        }
