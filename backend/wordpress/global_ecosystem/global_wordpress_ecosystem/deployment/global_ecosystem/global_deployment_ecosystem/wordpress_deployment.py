"""Prepare a local WordPress mirror manifest; never deploy remotely."""
import argparse
import hashlib
import json
import re
import shutil
import tempfile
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

def stage(repo_root: Path, destination: Path):
    root = repo_root.resolve(strict=True)
    destination = destination.absolute()
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    if destination.resolve().is_relative_to(root):
        raise ValueError("Stage outside source repository")
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    manifest = build_manifest(root)
    with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
        staging = Path(temp) / "stage"
        mirror = staging / config["mirror_root"]
        for relative, digest in manifest["files"].items():
            target = mirror / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / relative, target)
            if hashlib.sha256(target.read_bytes()).hexdigest() != digest:
                raise RuntimeError("Source changed: " + relative)
        gates = staging / "wordpress-gates"
        for plugin in config["plugins"]:
            target = gates / plugin["wordpress_gate"]
            target.parent.mkdir(parents=True, exist_ok=True)
            entry = config["source_root"] + "/" + plugin["source"] + "/" + plugin["entry"]
            name = "SUPREME SETU HUB" if plugin["source"] == "supreme_setu_hub" else "DR RAJESH KHANDELWAL IBC"
            header = (mirror / entry).read_text(encoding="utf-8")[:8192]
            version = re.search(r"(?m)^\s*\* Version: ([A-Za-z0-9.+_-]+)", header)
            if not version:
                raise ValueError("Missing plugin version: " + entry)
            gate_constant = plugin["source"].upper() + "_GATE_FILE"
            target.write_text(
                "<?php\n/**\n * Plugin Name: " + name + "\n * Version: " + version.group(1) + "\n * Requires PHP: 8.0\n * Update URI: false\n */\n"
                "if (!defined('ABSPATH')) { exit; }\n"
                "if (!defined('SUPREME_MIRROR_ROOT')) { return; }\n"
                "$root = realpath(SUPREME_MIRROR_ROOT);\n"
                "$entry = $root === false ? false : realpath($root . '/" + entry + "');\n"
                "if ($entry === false || !str_starts_with($entry, $root . DIRECTORY_SEPARATOR) || !is_readable($entry)) { return; }\n"
                "define('" + gate_constant + "', __FILE__);\n"
                "require_once $entry;\n", encoding="utf-8")
        (staging / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        # Exclusive creation prevents overwriting an existing destination.
        destination.mkdir()
        try:
            for item in staging.iterdir():
                shutil.move(str(item), destination / item.name)
        except Exception:
            shutil.rmtree(destination)
            raise
    return destination

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path.cwd())
    parser.add_argument("--destination", type=Path)
    args = parser.parse_args()
    if args.destination is None:
        print(json.dumps(build_manifest(args.repo_root), indent=2))
    else:
        print(stage(args.repo_root, args.destination))
