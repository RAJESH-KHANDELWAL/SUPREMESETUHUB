"""Canonical nested Python test entry for Backend Global Foundation."""
from backend.test.test_backend_global_foundation_ecosystem import BackendGlobalFoundationEcosystemTests
from backend.test.test_frontend_global_foundation_ecosystem import FrontendGlobalFoundationEcosystemTests

class TestBackendGlobalFoundation(BackendGlobalFoundationEcosystemTests):
    pass

class TestFrontendGlobalFoundation(FrontendGlobalFoundationEcosystemTests):
    pass
