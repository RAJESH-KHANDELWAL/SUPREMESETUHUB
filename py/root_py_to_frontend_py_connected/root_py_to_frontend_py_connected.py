from pathlib import Path
import json
root = Path(__file__).resolve().parents[2]
checks = {'root_directory': root.is_dir(), 'frontend_directory': (root / 'frontend').is_dir()}
result = {'direction': 'root_to_frontend', 'checks': checks, 'connected': all(checks.values())}
print(json.dumps(result, indent=2))
raise SystemExit(0 if result['connected'] else 1)
