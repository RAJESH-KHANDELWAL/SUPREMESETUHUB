#!/usr/bin/env python3
"""Audit generated Google Play services SDK and Gradle-plugin packages."""
from __future__ import annotations
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

REQUIRED = {
    "README.md", "official_metadata.json", "source_evidence.json",
    "lifecycle_status.json", "capabilities.json", "dependencies.json",
    "api_references.json", "availability.json", "manager.py", "manager.php",
    "test_manager.py", "test.py",
}
ROOT = Path("backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem")

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", default=".")
    parser.add_argument("--run-tests", action="store_true")
    args = parser.parse_args()
    root = Path(args.repo_root) / ROOT
    packages = sorted(p for p in root.iterdir() if p.is_dir() and p.name.startswith(("google_play_services_sdk_", "google_play_services_gradle_plugin_")) and p.name.endswith("_ecosystem"))
    errors = []
    counts = {"android_sdk": 0, "android_library": 0, "android_testing_library": 0, "gradle_plugin": 0}
    for package in packages:
        nested = [p for p in package.rglob("*") if p.is_dir() and p.name not in {"__pycache__", ".pytest_cache"}]
        missing = sorted(REQUIRED - {p.name for p in package.iterdir() if p.is_file()})
        if nested:
            errors.append(f"{package}: nested directories found: {nested}")
        if missing:
            errors.append(f"{package}: missing files: {missing}")
        try:
            metadata = json.loads((package / "official_metadata.json").read_text(encoding="utf-8"))
            evidence = json.loads((package / "source_evidence.json").read_text(encoding="utf-8"))
            if metadata.get("source_id") != "google_play_services_android_dependencies":
                errors.append(f"{package}: wrong source_id")
            if not evidence.get("source_url", "").startswith("https://developers.google.com/"):
                errors.append(f"{package}: missing official Google source URL")
            counts[metadata["entity_type"]] += 1
        except Exception as exc:
            errors.append(f"{package}: metadata/evidence error: {exc}")
            continue
        try:
            subprocess.run([sys.executable, "-m", "py_compile", str(package / "manager.py")], check=True, capture_output=True, text=True)
        except subprocess.CalledProcessError as exc:
            errors.append(f"{package}: manager.py compile failed: {exc.stderr}")
        if args.run_tests:
            try:
                subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", str(package), "-p", "test*.py"], check=True, capture_output=True, text=True)
            except subprocess.CalledProcessError as exc:
                errors.append(f"{package}: unit tests failed: {exc.stdout}\n{exc.stderr}")
        if shutil.which("php"):
            try:
                subprocess.run(["php", "-l", str(package / "manager.php")], check=True, capture_output=True, text=True)
            except subprocess.CalledProcessError as exc:
                errors.append(f"{package}: PHP lint failed: {exc.stderr}")
    report = {
        "status": "PASS" if not errors and counts == {"android_sdk": 65, "android_library": 3, "android_testing_library": 1, "gradle_plugin": 2} and len(packages) == 71 else "FAIL",
        "package_folders": len(packages), "entity_counts": counts,
        "required_files_per_package": len(REQUIRED), "flat_layout_required": True,
        "errors": errors,
    }
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
