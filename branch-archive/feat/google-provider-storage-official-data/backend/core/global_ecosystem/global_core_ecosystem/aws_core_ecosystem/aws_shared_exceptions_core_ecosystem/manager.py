"""AWS Core shared exceptions manager; metadata only."""
class AwsSharedExceptionsManager:
    PACKAGE="aws_shared_exceptions_core_ecosystem"; CAPABILITY="exceptions"; PURPOSE="Stable error-code and exception taxonomy."
    def status(self): return {"success":True,"provider":"aws","package":self.PACKAGE,"capability":self.CAPABILITY,"purpose":self.PURPOSE,"status":"SHARED_CORE_METADATA_ONLY","side_effects_enabled":False}
def get_manager(): return AwsSharedExceptionsManager()
__all__=["AwsSharedExceptionsManager","get_manager"]
