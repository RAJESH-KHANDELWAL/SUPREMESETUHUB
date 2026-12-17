import pytest
from backend.storage.global_ecosystem.global_storage_ecosystem.google_storage_ecosystem.google_cloud_storage import GoogleCloudStorageAdapter

class FakeTransport:
    def __init__(self): self.calls=[]
    def request(self,method,path,**kwargs):
        self.calls.append((method,path,kwargs))
        return {"items":[]}

def test_list_buckets_uses_api_transport_and_fresh_token():
    transport=FakeTransport()
    tokens=iter(["token-one"])
    adapter=GoogleCloudStorageAdapter(transport=transport,access_token_provider=lambda:next(tokens),project_id="project-123")
    assert adapter.list_buckets(page_size=25)=={"items":[]}
    assert transport.calls[0]==("GET","b",{"access_token":"token-one","query":{"project":"project-123","maxResults":25},"body":None})

def test_object_names_are_encoded_before_request():
    transport=FakeTransport()
    adapter=GoogleCloudStorageAdapter(transport=transport,access_token_provider=lambda:"token",project_id="project-123")
    adapter.get_object_metadata("my-bucket","folder/a b.txt")
    assert transport.calls[0][1]=="b/my-bucket/o/folder%2Fa%20b.txt"

def test_page_size_is_bounded():
    adapter=GoogleCloudStorageAdapter(transport=FakeTransport(),access_token_provider=lambda:"token",project_id="project-123")
    with pytest.raises(ValueError,match="PAGE_SIZE_MUST_BE_BETWEEN_1_AND_1000"):
        adapter.list_buckets(page_size=5000)
