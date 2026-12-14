"""Validation policies for Google provider configuration."""

ALLOWED_ENVIRONMENTS = ("development", "testing", "staging", "production")
MIN_REQUEST_TIMEOUT_SECONDS = 1
MAX_REQUEST_TIMEOUT_SECONDS = 300
MIN_RETRIES = 0
MAX_RETRIES = 10


def validate_google_config(values):
    errors = []
    environment = values.get("environment", "development")
    if environment not in ALLOWED_ENVIRONMENTS:
        errors.append("environment must be one of: " + ", ".join(ALLOWED_ENVIRONMENTS))
    if not isinstance(values.get("enabled", False), bool):
        errors.append("enabled must be a boolean")
    timeout = values.get("request_timeout_seconds", 30)
    if not isinstance(timeout, int) or isinstance(timeout, bool) or not MIN_REQUEST_TIMEOUT_SECONDS <= timeout <= MAX_REQUEST_TIMEOUT_SECONDS:
        errors.append(f"request_timeout_seconds must be an integer from {MIN_REQUEST_TIMEOUT_SECONDS} to {MAX_REQUEST_TIMEOUT_SECONDS}")
    retries = values.get("max_retries", 3)
    if not isinstance(retries, int) or isinstance(retries, bool) or not MIN_RETRIES <= retries <= MAX_RETRIES:
        errors.append(f"max_retries must be an integer from {MIN_RETRIES} to {MAX_RETRIES}")
    project_id = values.get("project_id", "")
    if project_id and (not isinstance(project_id, str) or not 6 <= len(project_id) <= 30 or not project_id[0].islower() or not all(ch.islower() or ch.isdigit() or ch == "-" for ch in project_id)):
        errors.append("project_id must be a valid lowercase Google Cloud project ID")
    return tuple(errors)
