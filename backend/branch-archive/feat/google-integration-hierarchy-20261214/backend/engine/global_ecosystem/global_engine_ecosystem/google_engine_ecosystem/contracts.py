"""Stable engine catalog contracts."""
REQUIRED_EVIDENCE_FIELDS = ("source_url","source_title","retrieved_at","verification_state","evidence_note")
VERIFICATION_STATES = {"OFFICIAL_VERIFIED","OFFICIAL_CANDIDATE","REPOSITORY_DEFINED","PENDING_VERIFICATION"}
RECORD_TYPES = {"product","api","tool","feature","capability","runtime","service"}
