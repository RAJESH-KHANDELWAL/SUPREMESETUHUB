"""Offline Google DNS entry points."""

ROUTE = {
    "scope": "dns",
    "source": "backend/dns/global_ecosystem/global_dns_ecosystem/google_dns/service.py",
    "check": "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_dns_ecosystem/test_google_dns_ecosystem.py",
    "workflow": ".github/workflows/workflow_google_dns_ecosystem.yml"
}
