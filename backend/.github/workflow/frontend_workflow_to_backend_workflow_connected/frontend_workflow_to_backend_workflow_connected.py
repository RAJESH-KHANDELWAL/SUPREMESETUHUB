"""Check frontend .github/workflow to backend .github/workflow."""
from pathlib import Path
import sys

ROOT = next((p for p in Path(__file__).resolve().parents if (p / ".github/workflow").is_dir() and (p / "backend/.github/workflow").is_dir() and (p / "frontend/.github/workflow").is_dir()), None)
if ROOT is None:
    raise RuntimeError("SUPREMESETUHUB repository root not found")
SOURCE = ROOT / "frontend/.github/workflow"
TARGET = ROOT / "backend/.github/workflow"
if SOURCE.is_dir() and TARGET.is_dir():
    print("PASS: frontend .github/workflow to backend .github/workflow")
    sys.exit(0)
print("FAIL: source or target directory is missing")
sys.exit(1)
