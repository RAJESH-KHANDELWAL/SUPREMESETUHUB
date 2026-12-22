"""Nested canonical entry point; delegates to the sibling compatibility runner."""
from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parents[1] / "ci_backend_global_wordpress_ecosystem.py"), run_name="__main__")
