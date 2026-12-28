"""Bada Business event catalog; current schedules require verification."""
from ..referrals import list_owner_referrals

EVENT_IDS = ("business_breakthrough_seminar", "digital_daily_event")


def list_events() -> list[dict[str, str]]:
    """Return event records from the canonical owner referral registry."""
    records = {record["id"]: record for record in list_owner_referrals()}
    return [records[event_id] for event_id in EVENT_IDS if event_id in records]


__all__ = ["EVENT_IDS", "list_events"]
