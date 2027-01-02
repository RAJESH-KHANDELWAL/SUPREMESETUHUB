"""Verify both Adobe CI indexes, test routes and workflow mirrors offline."""

from pathlib import Path
import ast
import yaml

ROOT = Path(__file__).resolve().parents[7]
TEST = Path("test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem")
CI = Path(
    "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem"
)
WORKFLOW = Path("global_ecosystem/global_workflow_ecosystem/workflow_adobe_ecosystem")
SUITES = ("core", "api", "engine", "database", "provider", "provider_api", "storage")
GOVERNANCE = ("master_governance_core", "provider_governance_core")


def check_file(path):
    file = ROOT / path
    if not file.is_file():
        raise FileNotFoundError(file)
    if file.suffix == ".py":
        ast.parse(file.read_text(encoding="utf-8"), filename=str(file))
    return file


def config(path):
    return yaml.safe_load(check_file(path).read_text(encoding="utf-8"))


def verify_index(prefix):
    base = prefix / CI
    index = config(base / "ci_adobe_ecosystem.yml")
    if set(index["components"]) != set(SUITES + GOVERNANCE):
        raise ValueError(f"Incorrect Adobe CI components in {base}")
    for key in ("", *SUITES, *GOVERNANCE):
        suffix = key + "_" if key else ""
        name = f"ci_adobe_{suffix}ecosystem"
        folder = base / "ci_adobe_core_ecosystem" if key in GOVERNANCE else base
        folder = folder / name if key else folder
        data = index
        if key:
            location = folder / f"{name}.yml"
            if index["components"][key] != str(location):
                raise ValueError(f"Incorrect CI configuration path for {name}")
            data = config(location)
        workflow = f".github/workflows/workflow_adobe_{suffix}ecosystem.yml"
        if data["executable_workflow"] != workflow:
            raise ValueError(f"Incorrect workflow for {name}")
        for language, ext in (("python", "py"), ("php", "php")):
            runner = folder / f"{name}.{ext}"
            if data[f"{language}_runner"] != str(runner):
                raise ValueError(f"Incorrect runner for {name}")
            check_file(runner)
            if key in GOVERNANCE:
                continue
            test_name = f"test_adobe_{suffix}ecosystem"
            target = TEST / test_name if key else TEST
            target = target / f"{test_name}.{ext}"
            check_file(prefix / target)
            if key and data[f"{language}_test"] != str(Path("backend") / target):
                raise ValueError(f"Incorrect test for {name}")
    for service in ("cloud", "server"):
        readme = check_file(base / f"ci_adobe_{service}_ecosystem" / "README.md")
        if "SCAFFOLD_ONLY" not in readme.read_text(encoding="utf-8"):
            raise ValueError(f"Review the implementation status of {service}")


def verify_workflow(key):
    suffix = key + "_" if key else ""
    name = f"workflow_adobe_{suffix}ecosystem"
    path = Path(".github/workflows") / f"{name}.yml"
    canonical = check_file(path).read_bytes()
    if not config(path).get("jobs"):
        raise ValueError(f"No jobs in {path}")
    if check_file(Path("backend") / path).read_bytes() != canonical:
        raise ValueError(f"Backend workflow differs from {path}")
    relative = WORKFLOW / "workflow_adobe_core_ecosystem" if key in GOVERNANCE else WORKFLOW
    if key:
        relative /= name
    for prefix in (Path("."), Path("backend")):
        for base in ("workflow", ".github/workflow", ".github/workflows"):
            mirror = prefix / base / relative / path.name
            if check_file(mirror).read_bytes() != canonical:
                raise ValueError(f"Workflow differs from {path}: {mirror}")


if __name__ == "__main__":
    for prefix in (Path("."), Path("backend")):
        verify_index(prefix)
    for key in ("", *SUITES, *GOVERNANCE, "cloud", "server"):
        verify_workflow(key)
    print("Adobe CI indexes, test paths and all six workflow mirrors passed.")
