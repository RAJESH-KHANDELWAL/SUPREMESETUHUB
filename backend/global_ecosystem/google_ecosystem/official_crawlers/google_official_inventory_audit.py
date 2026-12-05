#!/usr/bin/env python3
"""Audit official Google source snapshots and flat offering package folders."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

LAYERS = {
    "CORE": Path("backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem"),
    "API": Path("backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem"),
    "DATABASE": Path("backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem"),
    "STORAGE": Path("backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem"),
    "ENGINE": Path("backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem"),
    "SERVER": Path("backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem"),
    "CLOUD": Path("backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem"),
}
REQUIRED = {
    "README.md", "official_metadata.json", "source_evidence.json",
    "lifecycle_status.json", "capabilities.json", "dependencies.json",
    "api_references.json", "availability.json", "manager.py", "manager.php",
    "test_manager.py", "test.py",
}


def inspect_snapshot(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    records = data.get("records", [])
    names = [r.get("official_name") or r.get("api_name") for r in records]
    names = [n for n in names if n]
    return {
        "path": str(path),
        "records": len(records),
        "unique_names": len(set(n.casefold() for n in names)),
        "duplicate_name_count": len(names) - len(set(n.casefold() for n in names)),
        "valid_json": True,
    }


def inspect_layer(name: str, root: Path) -> dict:
    result = {"layer": name, "root_exists": root.is_dir(), "packages": 0, "nested_directories": [], "flat_layout_ok": True, "missing_files": []}
    if not root.is_dir():
        return result
    ignored = {"__pycache__", ".pytest_cache", ".git"}
    for child in sorted(root.iterdir()):
        if not child.is_dir() or child.name in ignored:
            continue
        result["packages"] += 1
        nested = [p.relative_to(root).as_posix() for p in child.rglob("*") if p.is_dir() and p.name not in ignored]
        result["nested_directories"].extend(nested)
        if nested:
            result["flat_layout_ok"] = False
        existing = {p.name for p in child.iterdir() if p.is_file()}
        missing = sorted(REQUIRED - existing)
        if missing:
            result["missing_files"].append({"package": child.name, "missing": missing})
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", default=".")
    parser.add_argument("--snapshot", action="append", default=[])
    parser.add_argument("--output", default="google_official_data/completeness_audit.json")
    args = parser.parse_args()
    root = Path(args.repo_root)
    snapshots = [inspect_snapshot(root / p) for p in args.snapshot]
    layers = [inspect_layer(k, root / v) for k, v in LAYERS.items()]
    report = {
        "status": "PARTIAL_NOT_FINAL",
        "scope_note": "Counts are source-specific; overlapping sources are not summed.",
        "snapshots": snapshots,
        "layers": layers,
        "flat_package_contract": sorted(REQUIRED),
        "completion_claim_allowed": False,
    }
    target = root / args.output
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
