"""Business manager for real-estate service and work workflows."""
from .catalog import get_catalog
from .service import RealEstateBusinessService
class RealEstateBusinessManager:
 def __init__(self): self.service=RealEstateBusinessService()
 def catalog(self): return get_catalog()
 def status(self): return self.service.status()
 def list_business_lines(self): return self.service.list_business_lines()
 def validate_offering(self, record): return self.service.validate_offering(record)
def get_manager(): return RealEstateBusinessManager()
__all__=["RealEstateBusinessManager","get_manager"]
