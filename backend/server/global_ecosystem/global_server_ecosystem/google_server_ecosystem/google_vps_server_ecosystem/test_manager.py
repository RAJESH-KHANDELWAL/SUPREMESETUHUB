"""Offline metadata checks for Virtual private server domain server namespace."""
from .manager import GoogleServerDomainManager

def test_server_domain_does_not_claim_live_resources():
    status = GoogleServerDomainManager().status()
    assert status["layer"] == "SERVER"
    assert status["namespace_present"] is True
    assert status["live_connection_verified"] is False
    assert status["resources_provisioned"] == 0
    assert status["deployments_performed"] == 0
