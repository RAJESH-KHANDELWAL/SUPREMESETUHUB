from pathlib import Path
import json
root = next((p for p in Path(__file__).resolve().parents if (p / 'backend').is_dir() and (p / 'frontend').is_dir()), None)
if root is None:
    raise RuntimeError('Repository root not found')
checks = {'from_directory': (root / 'frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem').is_dir(), 'to_directory': (root / 'frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem').is_dir()}
result = {'direction': 'frontend_to_frontend', 'checks': checks, 'connected': all(checks.values())}
print(json.dumps(result, indent=2))
raise SystemExit(0 if result['connected'] else 1)
