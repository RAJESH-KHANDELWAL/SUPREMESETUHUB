"""Server ecosystem contracts."""
REQUIRED_EVIDENCE_FIELDS = ("source_url","source_title","retrieved_at","verification_state","evidence_note")
VERIFICATION_STATES = {"OFFICIAL_VERIFIED","OFFICIAL_CANDIDATE","REPOSITORY_DEFINED","PENDING_VERIFICATION"}
DEPLOYMENT_MODELS = {"managed_compute","container","serverless","virtual_machine","edge","api_hosting","not_verified"}
