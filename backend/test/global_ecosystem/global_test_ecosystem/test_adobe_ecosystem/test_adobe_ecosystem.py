"""Run each selected Adobe Python suite exactly once."""

from pathlib import Path
import subprocess
import sys

SUITES = ("core", "api", "engine", "database", "provider", "storage", "cloud", "configuration", "dns", "integration", "model", "monitoring", "server", "master_governance_core", "provider_governance_core")


def main(args):
    suite = args.pop(0) if args and not args[0].startswith("-") else "all"
    if suite not in ("all", *SUITES):
        print(f"Unknown Adobe suite {suite!r}", file=sys.stderr)
        return 2

    directory = Path(__file__).resolve().parent
    targets = []
    for key in SUITES if suite == "all" else [suite]:
        name = f"test_adobe_{key}_ecosystem"
        base = directory / "test_adobe_core_ecosystem" if key.endswith("_governance_core") else directory
        target = base / name / f"{name}.py"
        if not target.is_file():
            print(f"Missing Adobe suite {target}", file=sys.stderr)
            return 2
        targets.append(str(target))

    return subprocess.call(
        [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *targets, *args],
        cwd=directory.parents[4],
    )


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
