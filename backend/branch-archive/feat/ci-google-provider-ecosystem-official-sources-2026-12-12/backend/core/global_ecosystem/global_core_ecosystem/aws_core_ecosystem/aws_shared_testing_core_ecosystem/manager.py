"""AWS Core shared testing manager; metadata only."""
class AwsSharedTestingManager:
    PACKAGE="aws_shared_testing_core_ecosystem"; CAPABILITY="testing"; PURPOSE="Shared test fixture and validation-helper metadata."
    def status(self): return {"success":True,"provider":"aws","package":self.PACKAGE,"capability":self.CAPABILITY,"purpose":self.PURPOSE,"status":"SHARED_CORE_METADATA_ONLY","side_effects_enabled":False}
def get_manager(): return AwsSharedTestingManager()
__all__=["AwsSharedTestingManager","get_manager"]
