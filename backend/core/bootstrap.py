from backend.engine.manager import EngineManager

from backend.database.engine import DatabaseEngine
from backend.engine.storage.manager import StorageEngine
from backend.engine.security.manager import SecurityEngine
from backend.engine.ai.manager import AIEngine
from backend.engine.app.manager import AppEngine
from backend.engine.foundation.manager import FoundationEngine
from backend.engine.work_business import WorkBusinessEngine
from backend.engine.leads_business import LeadsBusinessEngine
from backend.engine.sales_business import SalesBusinessEngine
from backend.engine.customer_business import CustomerBusinessEngine
from backend.engine.global_ecosystem.global_engine_ecosystem.global_infrastructure_engine_ecosystem import (
    get_infrastructure_engine,
)


class Bootstrap:
    def __init__(self):
        self.engine_manager = EngineManager()

    def register_engines(self):
        self.engine_manager.register_engine("database", DatabaseEngine())
        self.engine_manager.register_engine("storage", StorageEngine())
        self.engine_manager.register_engine("security", SecurityEngine())
        self.engine_manager.register_engine("ai", AIEngine())
        self.engine_manager.register_engine("app", AppEngine())
        self.engine_manager.register_engine("foundation", FoundationEngine())
        self.engine_manager.register_engine("work_business", WorkBusinessEngine())
        self.engine_manager.register_engine("leads_business", LeadsBusinessEngine())
        self.engine_manager.register_engine("sales_business", SalesBusinessEngine())
        self.engine_manager.register_engine("customer_business", CustomerBusinessEngine())
        self.engine_manager.register_engine(
            "global_infrastructure",
            get_infrastructure_engine(),
        )

    def boot(self):
        self.register_engines()
        self.engine_manager.start_all()

        statuses = self.engine_manager.engine_status()
        foundation_status = statuses.get("foundation")
        return {
            "foundation": "MAIN BASE FOUNDATION",
            "version": "1.0.0",
            "status": "STARTED_NOT_VERIFIED" if foundation_status == "RUNNING" else "DEGRADED",
            "engines": statuses,
            "modules": [
                "Core",
                "Config",
                "Identity",
                "Authentication",
                "Database",
                "Storage",
                "Security",
                "API",
                "AI",
                "APP",
                "Foundation",
                "Global Infrastructure",
                "Leads Business",
                "Sales Business",
                "Customer Business",
                "Work Business",
                "Users",
                "Organizations",
                "Roles",
                "Permissions",
                "File Manager",
                "Registry",
                "Synchronization",
                "Dependencies",
                "Audit",
            ],
        }

    def shutdown(self):
        self.engine_manager.stop_all()
        return {"status": "STOPPED"}
