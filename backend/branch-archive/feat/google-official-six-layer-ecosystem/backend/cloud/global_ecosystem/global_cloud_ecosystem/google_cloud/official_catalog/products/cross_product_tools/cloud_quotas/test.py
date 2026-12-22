"""Offline manifest contract test."""
import json
from pathlib import Path
def test_manifest_contract():
 x=json.loads(Path(__file__).with_name("manifest.json").read_text(encoding="utf-8"))
 assert x["provider"]=="GOOGLE_CLOUD" and x["product_id"].startswith("google-cloud:")
 assert x["official_source_url"].startswith("https://") and not x["live_connection_verified"]
