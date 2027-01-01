"""Check both Google CI indexes and all public language and test paths offline."""
from pathlib import Path
import ast
import json
import yaml

ROOT = Path(__file__).resolve().parents[5]
CI = Path("continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem")
TEST = Path("test/global_ecosystem/global_test_ecosystem/test_google_ecosystem")
SCOPES = (
    "api", "cloud", "configuration", "core", "database", "dns", "engine",
    "integration", "model", "monitoring", "provider", "server", "storage",
)
GOVERNANCE = ("master_governance_core", "provider_governance_core")


def require(path: Path) -> Path:
    path = ROOT / path
    if not path.is_file() or not path.stat().st_size:
        raise FileNotFoundError(path)
    return path


def compare(actual, expected, context):
    if actual != expected:
        raise ValueError(f"{context}: expected {expected!r}, got {actual!r}")


def config(path):
    return yaml.safe_load(require(path).read_text(encoding="utf-8"))


def entry(prefix, scope, extension):
    module = f"{prefix}_google_{scope}_ecosystem" if scope else f"{prefix}_google_ecosystem"
    base = Path(f"{prefix}_google_core_ecosystem") if scope in GOVERNANCE else Path()
    if scope:
        base /= module
    return base / f"{module}.{extension}"


def check_layer(layer: Path):
    catalog = config(layer / CI / "ci_google_ecosystem.yml")
    compare(catalog["schema_version"], 1, "Google CI version")
    components = catalog["components"]
    compare(set(components), {"google_" + x for x in SCOPES}, "registered suites")
    for scope in ("", *SCOPES, *GOVERNANCE):
        for lang in ("py", "php"):
            module = layer / lang / "global_ecosystem" / f"global_{lang}_ecosystem" / f"{lang}_google_ecosystem" / entry(lang, scope, lang)
            test = layer / TEST / entry("test", scope, lang)
            runner = layer / CI / entry("ci", scope, lang)
            for path in (module, test, runner):
                source = require(path)
                if lang == "py":
                    ast.parse(source.read_text(encoding="utf-8"), str(path))
            if scope in SCOPES:
                row = components["google_" + scope]
                field = "python" if lang == "py" else "php"
                compare(row[field + "_runner"], runner.as_posix(), scope)
                definition = layer / CI / entry("ci", scope, "yml")
                compare(row["configuration"], definition.as_posix(), scope)
                descriptor = config(definition)
                if scope == "core":
                    if "google-core-ci" not in descriptor["jobs"]:
                        raise ValueError("Missing Google Core CI job")
                else:
                    compare(descriptor["scope"], scope, str(definition))
                    compare(descriptor[field]["module"], module.as_posix(), str(definition))
                    compare(descriptor[field]["test"], test.as_posix(), str(definition))
        if scope:
            workflow = f".github/workflows/workflow_google_{scope}_ecosystem.yml"
            require(Path(workflow))
            if scope in SCOPES:
                compare(components["google_" + scope]["executable_workflow"], workflow, scope)
                require(layer / CI / f"ci_google_{scope}_ecosystem" / "README.md")
            else:
                path = entry("ci", scope, "yml")
                key = scope.split("_")[0]
                compare(components["google_core"]["governance"][key], (layer / CI / path).as_posix(), scope)
                compare(config(layer / CI / path), config(Path("backend") / CI / path), scope)
    print(f"{layer}: 13 Google suites, two governance packages and all parent entry points passed")


def check_core():
    core = Path("backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem")
    index = json.loads(require(core / "product_ecosystem_index.json").read_text(encoding="utf-8"))
    products = index["product_ecosystems"]
    if not products:
        raise ValueError("Empty Google Core index")
    for key in ("product_id", "core_path"):
        compare(len({x[key] for x in products}), len(products), "unique " + key)
    compare(len(products), index["source_offering_count"], "Google Core index size")
    for product in products:
        folder = Path(product["core_path"])
        compare(folder.parent, core, product["product_id"])
        for file in ("manager.py", "manager.php", "ecosystem_manifest.json"):
            require(folder / file)
    print(f"Google Core: {len(products)} product paths and Python/PHP managers verified")


if __name__ == "__main__":
    check_layer(Path())
    check_layer(Path("backend"))
    check_core()
