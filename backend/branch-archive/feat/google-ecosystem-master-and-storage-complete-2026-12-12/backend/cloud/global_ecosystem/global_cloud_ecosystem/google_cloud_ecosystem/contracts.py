"""Google Cloud catalog contracts."""
REQUIRED_EVIDENCE_FIELDS = ("source_url","source_title","retrieved_at","lifecycle_status","verification_state","evidence_note")
RECORD_TYPES = {"product","api","tool","feature","solution","capability"}
VERIFICATION_STATES = {"OFFICIAL_VERIFIED","OFFICIAL_CANDIDATE","REPOSITORY_DEFINED","PENDING_VERIFICATION"}
