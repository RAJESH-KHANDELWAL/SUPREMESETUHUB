"""Serialize Adobe workflow records for JSON consumers using the shared model."""

from dataclasses import asdict

from backend.global_ecosystem.adobe_ecosystem.model import AdobeWorkflowRecord


def workflow_payload(record: AdobeWorkflowRecord):
    if not all(value.strip() for value in (record.workflow_id, record.product, record.operation)):
        raise ValueError("Workflow ID, product and operation are required")
    payload = asdict(record)
    payload["created_at"] = record.created_at.isoformat()
    return payload
