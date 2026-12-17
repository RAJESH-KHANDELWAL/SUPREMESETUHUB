"""Pydantic response contracts for education taxonomy API."""
from pydantic import BaseModel
class TaxonomyStatus(BaseModel):
    ecosystem: str
    status: str
    layer: str
    execution_enabled: bool = False
class TaxonomySearchResponse(BaseModel):
    success: bool
    query: str
    count: int
