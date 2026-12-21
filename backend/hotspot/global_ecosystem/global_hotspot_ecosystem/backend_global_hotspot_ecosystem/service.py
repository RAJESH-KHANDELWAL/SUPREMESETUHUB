#!/usr/bin/env python3
"""Backend Global Hotspot service entry point. Status-only; no network mutation."""
from __future__ import annotations
import argparse
from pathlib import Path
from api import serve
from config import load_config

def main() -> int:
    parser = argparse.ArgumentParser(description="Backend Global Hotspot API service")
    parser.add_argument("--config", type=Path, default=Path(__file__).with_name("config.json"))
    args = parser.parse_args()
    config = load_config(args.config)
    serve(config)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
