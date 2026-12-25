from pathlib import Path
import json
root = Path(__file__).resolve().parents[2]
checks = {'frontend_directory': (root / 'frontend').is_dir(), 'py_directory': (root / 'py').is_dir()}
result = {'direction': 'frontend_to_root', 'checks': checks, 'connected': all(checks.values())}
print(json.dumps(result, indent=2))
raise SystemExit(0 if result['connected'] else 1)
