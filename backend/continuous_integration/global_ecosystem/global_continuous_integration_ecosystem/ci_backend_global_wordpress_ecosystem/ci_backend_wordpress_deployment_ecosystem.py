"""Read-only WordPress deployment CI."""
import subprocess
import sys
from pathlib import Path

def main():
    root = next(p for p in Path(__file__).resolve().parents if (p / ".github").is_dir())
    subprocess.run([sys.executable, "-m", "pytest", "-q", "backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_wordpress_ecosystem/test_backend_wordpress_deployment_ecosystem.py"], cwd=root, check=True)
    subprocess.run([sys.executable, "backend/wordpress/global_ecosystem/global_wordpress_ecosystem/deployment/global_ecosystem/global_deployment_ecosystem/wordpress_deployment.py", "--repo-root", str(root)], cwd=root, check=True, stdout=subprocess.DEVNULL)
    print("WordPress deployment Python CI passed")

if __name__ == "__main__":
    main()
