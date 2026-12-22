"""Official DigitalOcean product directory, transcribed from DigitalOcean Docs.

This is a documentation inventory, not an entitlement, availability, or live-service check.
"""
from __future__ import annotations

from copy import deepcopy
from typing import Any

SOURCE_URL = "https://docs.digitalocean.com/products/"
LAST_VERIFIED = "2026-12-01"

PRODUCTS: tuple[dict[str, Any], ...] = (
    # AI-Native Cloud
    {"id":"managed-agents","name":"Managed Agents","category":"ai_native_cloud","classification":"documented","source_url":SOURCE_URL},
    {"id":"harness-runtime","name":"Harness Runtime","category":"ai_native_cloud","classification":"public_preview","source_url":SOURCE_URL},
    {"id":"action-gateway","name":"Action Gateway","category":"ai_native_cloud","classification":"public_preview","source_url":SOURCE_URL},
    {"id":"inference","name":"Inference","category":"ai_native_cloud","classification":"documented","source_url":SOURCE_URL},
    {"id":"evaluations","name":"Evaluations","category":"ai_native_cloud","classification":"documented","source_url":SOURCE_URL},
    {"id":"gpu-droplets","name":"GPU Droplets","category":"ai_native_cloud","classification":"documented","source_url":SOURCE_URL},
    {"id":"one-click-models","name":"1-Click Models","category":"ai_native_cloud","classification":"documented","source_url":SOURCE_URL},
    {"id":"bare-metal-gpus","name":"Bare Metal GPUs","category":"ai_native_cloud","classification":"documented","source_url":SOURCE_URL},
    {"id":"paperspace","name":"Paperspace","category":"ai_native_cloud","classification":"separate_platform","source_url":SOURCE_URL},
    # Compute
    {"id":"droplets","name":"Droplets","category":"compute","classification":"documented","source_url":SOURCE_URL},
    {"id":"app-platform","name":"App Platform","category":"compute","classification":"documented","source_url":SOURCE_URL},
    {"id":"kubernetes","name":"Kubernetes (DOKS)","category":"compute","classification":"documented","source_url":SOURCE_URL},
    {"id":"functions","name":"Functions","category":"compute","classification":"documented","source_url":SOURCE_URL},
    {"id":"cloudways","name":"Cloudways","category":"compute","classification":"separate_platform","source_url":SOURCE_URL},
    {"id":"microvms","name":"MicroVMs","category":"compute","classification":"documented","source_url":SOURCE_URL},
    # Data Services and managed database engines
    {"id":"managed-databases","name":"Managed Databases","category":"data_services","classification":"documented","source_url":SOURCE_URL},
    {"id":"postgresql","name":"PostgreSQL","category":"managed_database_engine","classification":"documented","source_url":SOURCE_URL},
    {"id":"mysql","name":"MySQL","category":"managed_database_engine","classification":"documented","source_url":SOURCE_URL},
    {"id":"kafka","name":"Kafka","category":"managed_database_engine","classification":"documented","source_url":SOURCE_URL},
    {"id":"mongodb","name":"MongoDB","category":"managed_database_engine","classification":"documented","source_url":SOURCE_URL},
    {"id":"opensearch","name":"OpenSearch","category":"managed_database_engine","classification":"documented","source_url":SOURCE_URL},
    {"id":"valkey","name":"Valkey","category":"managed_database_engine","classification":"documented","source_url":SOURCE_URL},
    {"id":"vector-databases","name":"Vector Databases","category":"data_services","classification":"documented","source_url":SOURCE_URL},
    {"id":"weaviate","name":"Weaviate","category":"vector_database_engine","classification":"public_preview","source_url":SOURCE_URL},
    {"id":"vector-opensearch","name":"OpenSearch (Vector Database)","category":"vector_database_engine","classification":"documented","source_url":SOURCE_URL},
    {"id":"vector-postgresql","name":"PostgreSQL (Vector Database)","category":"vector_database_engine","classification":"documented","source_url":SOURCE_URL},
    {"id":"agent-data-services","name":"Agent Data Services","category":"data_services","classification":"private_preview","source_url":SOURCE_URL},
    {"id":"knowledge-bases","name":"Knowledge Bases","category":"data_services","classification":"documented","source_url":SOURCE_URL},
    # Storage
    {"id":"volumes","name":"Volumes Block Storage","category":"storage","classification":"documented","source_url":SOURCE_URL},
    {"id":"spaces","name":"Spaces Object Storage","category":"storage","classification":"documented","source_url":SOURCE_URL},
    {"id":"network-file-storage","name":"Network File Storage (NFS)","category":"storage","classification":"documented","source_url":SOURCE_URL},
    # Containers and Images
    {"id":"snapshots","name":"Snapshots","category":"containers_and_images","classification":"documented","source_url":SOURCE_URL},
    {"id":"backups","name":"Backups","category":"containers_and_images","classification":"documented","source_url":SOURCE_URL},
    {"id":"snapshooter","name":"SnapShooter","category":"containers_and_images","classification":"partner_integration","source_url":SOURCE_URL},
    {"id":"marketplace","name":"Marketplace","category":"containers_and_images","classification":"marketplace","source_url":SOURCE_URL},
    {"id":"custom-images","name":"Custom Images","category":"containers_and_images","classification":"documented","source_url":SOURCE_URL},
    {"id":"container-registry","name":"Container Registry","category":"containers_and_images","classification":"documented","source_url":SOURCE_URL},
    # Networking
    {"id":"domains-dns","name":"Domains and DNS","category":"networking","classification":"documented","source_url":SOURCE_URL},
    {"id":"reserved-ips","name":"Reserved IPs","category":"networking","classification":"documented","source_url":SOURCE_URL},
    {"id":"load-balancers","name":"Load Balancers","category":"networking","classification":"documented","source_url":SOURCE_URL},
    {"id":"cloud-firewalls","name":"Cloud Firewalls","category":"networking","classification":"documented","source_url":SOURCE_URL},
    {"id":"ipv6","name":"IPv6","category":"networking","classification":"documented","source_url":SOURCE_URL},
    {"id":"vpc","name":"VPC","category":"networking","classification":"documented","source_url":SOURCE_URL},
    {"id":"ddos-protection","name":"DDoS Protection","category":"networking","classification":"documented","source_url":SOURCE_URL},
    # Management
    {"id":"cspm","name":"Cloud Security Posture Management (CSPM)","category":"management","classification":"documented","source_url":SOURCE_URL},
    {"id":"insights","name":"Insights","category":"management","classification":"documented","source_url":SOURCE_URL},
    {"id":"projects","name":"Projects","category":"management","classification":"documented","source_url":SOURCE_URL},
    {"id":"uptime","name":"Uptime","category":"management","classification":"documented","source_url":SOURCE_URL},
    {"id":"secrets-manager","name":"Secrets Manager","category":"management","classification":"public_preview","source_url":SOURCE_URL},
)

def get_product_catalog() -> dict[str, Any]:
    return {"provider":"digitalocean","source_url":SOURCE_URL,"last_verified":LAST_VERIFIED,
            "product_count":len(PRODUCTS),"products":deepcopy(list(PRODUCTS))}

def list_products(category: str | None = None) -> list[dict[str, Any]]:
    rows = PRODUCTS if category is None else tuple(p for p in PRODUCTS if p["category"] == category)
    return deepcopy(list(rows))

def get_product(product_id: str) -> dict[str, Any] | None:
    for product in PRODUCTS:
        if product["id"] == product_id:
            return deepcopy(product)
    return None
