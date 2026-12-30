"""Prepare a local WordPress mirror manifest; never deploy remotely."""
import argparse
import hashlib
import json
from pathlib import Path

CONFIG = Path(__file__).with_name("wordpress_deployment.json")

def build_manifest(repo_root: Path) -> dict:
    root = repo_root.resolve(strict=True)
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    source = (root / config["source_root"]).resolve(strict=True)
    if not source.is_relative_to(root):
        raise ValueError("Source outside repository")
    files = {}
    for plugin in config["plugins"]:
        folder = source / plugin["source"]
        if folder.is_symlink() or not (folder / plugin["entry"]).is_file():
            raise ValueError("Invalid plugin entry: " + str(folder))
        for file in sorted(folder.rglob("*")):
            if file.is_symlink():
                raise ValueError("Symlink not allowed: " + str(file))
            if file.is_file():
                files[file.relative_to(root).as_posix()] = hashlib.sha256(file.read_bytes()).hexdigest()
    return {"mirror_root": config["mirror_root"], "files": files, "remote_deployment": False}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    print(json.dumps(build_manifest(args.repo_root), indent=2))
