"""Compatibility for callers that still use the old nested runner path."""
from pathlib import Path
import runpy

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).resolve().parents[1] / "ci_google_ecosystem.py"), run_name="__main__")
