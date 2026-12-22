from pathlib import Path
import subprocess,sys

def test_role_module_contract():
    root=next(p for p in Path(__file__).resolve().parents if (p/"backend"/"role"/"global_ecosystem"/"global_role_ecosystem").is_dir())
    m=root/"backend"/"role"/"global_ecosystem"/"global_role_ecosystem"
    assert (m/"README.md").is_file()
    assert (m/"__init__.py").is_file()
    assert (m/"manager.py").is_file()
    r=subprocess.run([sys.executable,"-m","py_compile",str(m/"manager.py")],capture_output=True,text=True)
    assert r.returncode==0,r.stderr
