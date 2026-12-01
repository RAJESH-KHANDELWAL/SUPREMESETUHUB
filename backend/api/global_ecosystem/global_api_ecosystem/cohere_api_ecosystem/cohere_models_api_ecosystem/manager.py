"""Cohere model-list endpoint metadata; no network calls."""
ENDPOINT = {"name":"Models","method":"GET","path":"/v1/models","version":"v1","url":"https://docs.cohere.com/reference/list-models","live_call_enabled":False}
def get_catalog(): return dict(ENDPOINT)
