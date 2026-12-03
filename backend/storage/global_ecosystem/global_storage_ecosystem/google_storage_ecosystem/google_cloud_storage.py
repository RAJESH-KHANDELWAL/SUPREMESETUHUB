"""Authenticated Google Cloud Storage JSON API adapter for server-side operations."""
from __future__ import annotations
from typing import Any, Callable
from urllib.parse import quote
from backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem.transport import GoogleRESTAPIService

class GoogleCloudStorageRESTTransport(GoogleRESTAPIService):
    """Google Cloud Storage JSON API endpoint using the shared API transport."""
    API_ROOT = "https://storage.googleapis.com/storage/v1"
    SERVICE_NAME = "Google Cloud Storage"

class GoogleCloudStorageAdapter:
    """Thin storage adapter using the API layer's shared Google REST transport.

    A token provider is called for every request; access tokens are never retained.
    """
    def __init__(self, *, access_token_provider: Callable[[], str], project_id: str,
                 transport: Any | None = None) -> None:
        selected_transport = transport if transport is not None else GoogleCloudStorageRESTTransport()
        if not callable(getattr(selected_transport,"request",None)):
            raise TypeError("GOOGLE_REST_TRANSPORT_REQUIRED")
        if not callable(access_token_provider):
            raise TypeError("GOOGLE_ACCESS_TOKEN_PROVIDER_REQUIRED")
        if not isinstance(project_id,str) or not project_id.strip():
            raise ValueError("GOOGLE_CLOUD_PROJECT_ID_REQUIRED")
        self.transport=selected_transport
        self.access_token_provider=access_token_provider
        self.project_id=project_id.strip()

    def _request(self,method: str,path: str,*,query: dict[str,Any] | None=None,body: dict[str,Any] | None=None) -> Any:
        token=self.access_token_provider()
        if not isinstance(token,str) or not token.strip():
            raise ValueError("GOOGLE_OAUTH_ACCESS_TOKEN_REQUIRED")
        return self.transport.request(method,path,access_token=token,query=query,body=body)

    def list_buckets(self,*,page_token: str | None=None,page_size: int=100) -> dict[str,Any]:
        if not isinstance(page_size,int) or page_size<1 or page_size>1000:
            raise ValueError("PAGE_SIZE_MUST_BE_BETWEEN_1_AND_1000")
        query={"project":self.project_id,"maxResults":page_size}
        if page_token:
            query["pageToken"]=page_token
        return self._request("GET","b",query=query)

    def list_objects(self,bucket: str,*,prefix: str | None=None,page_token: str | None=None,page_size: int=100) -> dict[str,Any]:
        if not isinstance(bucket,str) or not bucket.strip():
            raise ValueError("GOOGLE_STORAGE_BUCKET_REQUIRED")
        if not isinstance(page_size,int) or page_size<1 or page_size>1000:
            raise ValueError("PAGE_SIZE_MUST_BE_BETWEEN_1_AND_1000")
        query={"maxResults":page_size}
        if prefix is not None:
            query["prefix"]=prefix
        if page_token:
            query["pageToken"]=page_token
        return self._request("GET",f"b/{quote(bucket.strip(),safe='')}/o",query=query)

    def get_object_metadata(self,bucket: str,object_name: str) -> dict[str,Any]:
        if not isinstance(bucket,str) or not bucket.strip():
            raise ValueError("GOOGLE_STORAGE_BUCKET_REQUIRED")
        if not isinstance(object_name,str) or not object_name:
            raise ValueError("GOOGLE_STORAGE_OBJECT_REQUIRED")
        path=f"b/{quote(bucket.strip(),safe='')}/o/{quote(object_name,safe='')}"
        return self._request("GET",path)

__all__=["GoogleCloudStorageAdapter","GoogleCloudStorageRESTTransport"]
