"""Generic CI entry point for a backend domain ecosystem."""
from pathlib import Path
import re, subprocess, sys

def main():
    match = re.fullmatch(r"ci_backend_(.+)_ecosystem", Path(__file__).resolve().parent.name)
    if not match: raise RuntimeError("Unexpected CI folder name")
    domain = match.group(1)
    root = next((p for p in Path(__file__).resolve().parents if (p/"backend"/domain/"global_ecosystem"/f"global_{domain}_ecosystem").is_dir()), None)
    if root is None: raise RuntimeError(f"Backend {domain} module not found")
    module = root/"backend"/domain/"global_ecosystem"/f"global_{domain}_ecosystem"
    missing = [str(module/f) for f in ("README.md","__init__.py","manager.py") if not (module/f).is_file()]
    if missing: print("\\n".join(missing), file=sys.stderr); return 1
    result = subprocess.run([sys.executable,"-m","py_compile",str(module/"manager.py")],check=False)
    if result.returncode: return result.returncode
    print(f"Backend {domain} CI passed")
    return 0
if __name__ == "__main__": raise SystemExit(main())
