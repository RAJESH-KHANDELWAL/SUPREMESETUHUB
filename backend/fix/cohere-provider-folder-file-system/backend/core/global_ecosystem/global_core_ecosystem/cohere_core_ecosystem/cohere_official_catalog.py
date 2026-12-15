"""Official Cohere product, model-family and API inventory snapshot.

Sources are Cohere-owned product and documentation pages. This is a dated
inventory snapshot, not a claim that every model is generally available to
every account, deployment platform or region.
"""
from __future__ import annotations

SOURCE_DATE = "2026-12-01"
SOURCES = {
    "products": "https://cohere.com/products",
    "models": "https://docs.cohere.com/docs/models",
    "api": "https://docs.cohere.com/reference/about",
    "platforms": "https://docs.cohere.com/docs/get-started-installation",
}

PRODUCTS = [
    {"name": "North", "kind": "enterprise_agentic_workspace"},
    {"name": "Compass", "kind": "enterprise_search_bundle"},
    {"name": "Command", "kind": "generative_model_family"},
    {"name": "Embed", "kind": "embedding_model_family"},
    {"name": "Rerank", "kind": "reranking_model_family"},
    {"name": "Parse", "kind": "document_vision_parsing"},
    {"name": "Cohere Transcribe", "kind": "speech_to_text"},
]

MODEL_FAMILIES = {
    "command": [
        "command-a-plus-05-2026", "command-a-03-2025",
        "command-r7b-12-2024", "command-a-translate-08-2025",
        "command-a-reasoning-08-2025", "command-a-vision-07-2025",
        "command-r-08-2024", "command-r-plus-08-2024",
    ],
    "north": ["north-small-translate-1.0", "north-mini-code-1.0"],
    "embed": [
        "embed-v5.0-pro", "embed-v5.0-fast", "embed-v4.0",
        "embed-english-v3.0", "embed-english-light-v3.0",
        "embed-multilingual-v3.0", "embed-multilingual-light-v3.0",
    ],
    "rerank": [
        "rerank-v5.0-pro", "rerank-v5.0-fast", "rerank-v4.0-pro",
        "rerank-v4.0-fast", "rerank-v3.5", "rerank-english-v3.0",
        "rerank-multilingual-v3.0",
    ],
    "parse": ["parse-v5.0"],
    "transcribe": [
        "cohere-transcribe-03-2026", "cohere-transcribe-arabic-07-2026",
    ],
    "aya": [
        "tiny-aya-global", "tiny-aya-earth", "tiny-aya-fire",
        "tiny-aya-water", "c4ai-aya-expanse-32b", "c4ai-aya-vision-32b",
    ],
}

API_ENDPOINTS = [
    {"name": "Chat", "method": "POST", "path": "/v2/chat", "url": "https://docs.cohere.com/v2/reference/chat"},
    {"name": "Embed", "method": "POST", "path": "/v2/embed", "url": "https://docs.cohere.com/reference/embed"},
    {"name": "Rerank", "method": "POST", "path": "/v2/rerank", "url": "https://docs.cohere.com/reference/rerank"},
    {"name": "Parse", "method": "POST", "path": "/v2/parse", "url": "https://docs.cohere.com/v2/reference/parse"},
    {"name": "Audio Transcriptions", "method": "POST", "path": "/v2/audio/transcriptions", "url": "https://docs.cohere.com/reference/create-audio-transcription"},
]

ACCESS_PLATFORMS = [
    "Cohere Platform", "Model Vault", "Private Deployments",
    "Amazon Bedrock", "Amazon SageMaker", "Microsoft Azure AI Foundry",
    "Oracle OCI Generative AI Service", "OpenRouter",
]

SDK_LANGUAGES = ["Python", "TypeScript", "Java", "Go"]

def get_catalog():
    """Return a defensive copy of the official Cohere inventory snapshot."""
    return {
        "source_date": SOURCE_DATE,
        "sources": dict(SOURCES),
        "products": [dict(item) for item in PRODUCTS],
        "product_count": len(PRODUCTS),
        "model_families": {key: list(value) for key, value in MODEL_FAMILIES.items()},
        "model_count": sum(len(value) for value in MODEL_FAMILIES.values()),
        "api_endpoints": [dict(item) for item in API_ENDPOINTS],
        "api_endpoint_count": len(API_ENDPOINTS),
        "access_platforms": list(ACCESS_PLATFORMS),
        "sdk_languages": list(SDK_LANGUAGES),
        "coverage_note": (
            "Model IDs are the live entries shown in the official model catalogue "
            "snapshot; legacy, deprecated and retired IDs are intentionally not "
            "counted as active. Product availability and entitlement vary by platform."
        ),
    }
