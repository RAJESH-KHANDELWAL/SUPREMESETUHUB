"""Strict contract tests for the shared entity relationship API registry."""
import json
import pytest
from backend.api.global_ecosystem.global_api_ecosystem.global_entity_relationships_api_ecosystem import service

def _write_registry(path,records):
    path.write_text(json.dumps({"schema_version":"1.0","records":records}),encoding="utf-8")
    return path

def _record(**overrides):
    record={"relationship_id":"r1","source_entity_id":"company:1","target_entity_id":"platform:1","relationship_type":"owns","verification_status":"UNVERIFIED","source_urls":[],"metadata":{}}
    record.update(overrides)
    return record

def test_empty_registry_is_valid(monkeypatch,tmp_path):
    monkeypatch.setattr(service,"DATA_PATH",tmp_path/"missing.json")
    assert service.load_relationships()==[]

def test_valid_relationship_is_normalized(monkeypatch,tmp_path):
    data=_write_registry(tmp_path/"relationships.json",[_record(relationship_type=" OWNS ",verification_status="unverified")])
    monkeypatch.setattr(service,"DATA_PATH",data)
    result=service.load_relationships()
    assert result[0]["relationship_type"]=="owns"
    assert result[0]["verification_status"]=="UNVERIFIED"

@pytest.mark.parametrize("record",[None,{},_record(relationship_id=" "),_record(source_entity_id=" "),_record(target_entity_id=""),_record(relationship_type="unknown"),_record(verification_status="made-up"),_record(source_urls="https://example.org"),_record(metadata=[]),_record(source_entity_id="same",target_entity_id="same"),_record(verification_status="VERIFIED",source_urls=[]),_record(verification_status="VERIFIED",source_urls=["ftp://example.org/evidence"])])
def test_invalid_records_are_rejected(monkeypatch,tmp_path,record):
    data=_write_registry(tmp_path/"relationships.json",[record])
    monkeypatch.setattr(service,"DATA_PATH",data)
    with pytest.raises(ValueError):
        service.load_relationships()

def test_verified_relationship_requires_http_provenance(monkeypatch,tmp_path):
    data=_write_registry(tmp_path/"relationships.json",[_record(verification_status="verified",source_urls=["https://example.org/evidence"])])
    monkeypatch.setattr(service,"DATA_PATH",data)
    result=service.load_relationships()
    assert result[0]["verification_status"]=="VERIFIED"

def test_duplicate_relationship_ids_are_rejected(monkeypatch,tmp_path):
    data=_write_registry(tmp_path/"relationships.json",[_record(),_record()])
    monkeypatch.setattr(service,"DATA_PATH",data)
    with pytest.raises(ValueError,match="Duplicate"):
        service.load_relationships()

def test_invalid_registry_shapes_are_rejected(monkeypatch,tmp_path):
    data=tmp_path/"relationships.json"
    data.write_text('{"records": {}}',encoding="utf-8")
    monkeypatch.setattr(service,"DATA_PATH",data)
    with pytest.raises(ValueError):
        service.load_relationships()

def test_search_filters_use_canonical_relationship_types(monkeypatch,tmp_path):
    data=_write_registry(tmp_path/"relationships.json",[_record()])
    monkeypatch.setattr(service,"DATA_PATH",data)
    assert len(service.search_relationships(entity_id="company:1"))==1
    assert len(service.search_relationships(relationship_type="OWNS"))==1
    with pytest.raises(ValueError):
        service.search_relationships(relationship_type="unknown")
