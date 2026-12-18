"""Files API endpoint metadata; no HTTP transport."""
API_FAMILY={"provider": "deepseek", "family": "files", "name": "Files API", "operations": [{"method": "POST", "path": "/files"}, {"method": "GET", "path": "/files"}, {"method": "GET", "path": "/files/{file_id}"}, {"method": "DELETE", "path": "/files/{file_id}"}], "official_reference": "https://api-docs.deepseek.com/guides/files_api/", "source_date": "2026-12-01", "live_call_enabled": False}
def get_catalog(): return dict(API_FAMILY)
