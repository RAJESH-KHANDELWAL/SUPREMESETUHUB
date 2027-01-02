"""Offline checks for Adobe model."""

if __name__ == "__main__":
    from pathlib import Path
    import subprocess
    import sys

    runner = Path(__file__).resolve().parents[1] / "test_adobe_ecosystem.py"
    raise SystemExit(subprocess.call([sys.executable, str(runner), "model", *sys.argv[1:]]))

import json
import pytest

from backend.model.global_ecosystem.global_model_ecosystem.adobe_model_ecosystem.manager import AdobeWorkflowRecord, workflow_payload


def test_record_serialization():
    record = AdobeWorkflowRecord("job", "Acrobat", "export")
    payload = json.loads(json.dumps(workflow_payload(record)))
    assert payload["created_at"] == record.created_at.isoformat()
    assert payload["status"] == "catalog_only"
    with pytest.raises(ValueError):
        workflow_payload(AdobeWorkflowRecord(" ", "Acrobat", "export"))
