from pathlib import Path
import subprocess
import sys


def test_backend_global_feature_module_contract():
    root = next(
        parent for parent in Path(__file__).resolve().parents
        if (parent / "backend/global_ecosystem/global_feature_ecosystem").is_dir()
    )
    module = root / "backend/global_ecosystem/global_feature_ecosystem"
    for filename in ("README.md", "__init__.py", "models.py", "registry.py", "service.py"):
        assert (module / filename).is_file()
    result = subprocess.run(
        [sys.executable, "-m", "compileall", "-q", str(module)],
        capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
