"""Framework-neutral read endpoints for normal standard advanced enterprise supreme relationship tiers API."""
from http import HTTPStatus
from ..services.handler import RelationshipAPIService
SERVICE=RelationshipAPIService()
def get_relationship(relationship_id):
 record=SERVICE.get(relationship_id)
 return {"status":int(HTTPStatus.OK if record is not None else HTTPStatus.NOT_FOUND),"body":record if record is not None else {"error":"relationship_not_found"}}
def list_relationships(entity_id): return {"status":int(HTTPStatus.OK),"body":SERVICE.list_for_entity(entity_id)}
