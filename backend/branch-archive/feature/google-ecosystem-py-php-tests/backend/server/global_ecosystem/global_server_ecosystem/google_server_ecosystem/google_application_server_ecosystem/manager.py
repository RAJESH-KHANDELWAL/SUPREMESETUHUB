"""Read-only manager for the Application server domain repository namespace."""
from pathlib import Path
ROOT = Path(__file__).resolve().parent
class GoogleServerDomainManager:
    def status(self):
        return {"provider":"Google","domain":"Application server domain","layer":"SERVER","namespace_present":ROOT.is_dir(),"live_connection_verified":False,"resources_provisioned":0,"deployments_performed":0}
def get_manager():
    return GoogleServerDomainManager()
