"""Structural connectivity check for backend -> frontend workflow directories."""
from pathlib import Path
import sys


def find_repository_root() -> Path:
    current = Path(__file__).resolve()
    for parent in current.parents:
        if (parent / ".github" / "workflow").is_dir() and (parent / "backend" / ".github" / "workflow").is_dir():
            return parent
    raise RuntimeError("SUPREMESETUHUB repository root could not be located")


ROOT = find_repository_root()
SOURCE = ROOT / "backend/.github/workflow"
TARGET = ROOT / "frontend/.github/workflow"

if SOURCE.is_dir() and TARGET.is_dir():
    print(f"PASS: {from} workflow directory exists: {SOURCE}")
    print(f"PASS: {to} workflow directory exists: {TARGET}")
    sys.exit(0)

print(f"FAIL: missing workflow directory: {SOURCE if not SOURCE.is_dir() else TARGET}")
sys.exit(1)
