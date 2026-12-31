"""Check Google Core governance registrations and Markdown references offline."""

import argparse
from pathlib import Path
import re
from urllib.parse import urlsplit

import yaml


CI = Path("backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem")
CORE = Path("backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem")
HOSTS = {
    "master": {"policies.google.com"},
    "provider": {"developers.google.com", "cloud.google.com"},
}


def config(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError(f"Invalid configuration in {path}")
    return data


def validate(scope: str) -> None:
    package = f"google_{scope}_governance_core_ecosystem"
    parent = config(CI / "ci_google_ecosystem.yml")
    core = parent["components"]["google_core"]
    expected = CI / "ci_google_core_ecosystem" / f"ci_{package}" / f"ci_{package}.yml"
    if core["governance"][scope] != expected.as_posix():
        raise ValueError(f"Expected {scope} registration at {expected}")

    rules = config(expected)
    source = CORE / package / "README.md"
    if rules["source"] != source.as_posix() or rules["validation"] != "offline_reference_presence":
        raise ValueError(f"Invalid source or validation mode in {expected}")

    required = rules["required_links"]
    if not isinstance(required, list) or not required:
        raise ValueError(f"No required links in {expected}")
    for link in required:
        if not isinstance(link, str):
            raise ValueError(f"Non-text link in {expected}")
        url = urlsplit(link)
        if url.scheme != "https" or url.netloc not in HOSTS[scope]:
            raise ValueError(f"Unexpected Google policy URL in {expected}")
    if len(set(required)) != len(required):
        raise ValueError(f"Duplicate policy link in {expected}")

    document = source.read_text(encoding="utf-8")
    links = set(re.findall(r"(?m)^[ \t]*[-*+] +\[[^\]\n]+\]\(([^)\s]+)\)", document))
    missing = set(required) - links
    if missing:
        raise ValueError(f"{source} is missing {', '.join(sorted(missing))}")
    print(f"Google {scope} governance passed ({len(required)} required links, offline)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scope", choices=HOSTS)
    try:
        validate(parser.parse_args().scope)
    except (OSError, KeyError, TypeError, ValueError, yaml.YAMLError) as exc:
        parser.exit(1, f"Google Core governance check failed: {exc}\n")
