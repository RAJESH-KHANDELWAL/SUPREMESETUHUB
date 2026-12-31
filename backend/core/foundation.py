from backend.foundation.manager import BackendFoundationManager


class CoreFoundation:
    """
    CORE → MAIN BASE FOUNDATION bridge.

    CORE की actual business/management responsibility
    CORE में ही रहेगी।
    """

    NAME = "CORE FOUNDATION BRIDGE"

    def __init__(self):
        self.foundation = BackendFoundationManager()

    def initialize(self):
        return self.foundation.initialize()

    def health(self):
        return self.foundation.health()

    def shutdown(self):
        return self.foundation.shutdown()
