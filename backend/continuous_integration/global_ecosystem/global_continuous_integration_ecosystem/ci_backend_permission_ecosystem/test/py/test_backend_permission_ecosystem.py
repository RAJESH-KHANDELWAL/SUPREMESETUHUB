from pathlib import Path
import re, subprocess, sys

def test_backend_domain_module_contract():
    folder = Path(__file__).resolve().parents[2]
    match = re.fullmatch(r"ci_backend_(.+)_ecosystem", folder.name)
    assert match, f"Unexpected CI folder: {folder.name}"
    domain = match.group(1)
    root = next((p for p in Path(__file__).resolve().parents if (p/"backend"/domain/"global_ecosystem"/f"global_{domain}_ecosystem").is_dir()), None)
    assert root is not None, f"Backend {domain} module not found"
    module = root/"backend"/domain/"global_ecosystem"/f"global_{domain}_ecosystem"
    assert all((module/f).is_file() for f in ("README.md","__init__.py","manager.py"))
    result = subprocess.run([sys.executable,"-m","py_compile",str(module/"manager.py")],capture_output=True,text=True)
    assert result.returncode == 0, result.stderr
