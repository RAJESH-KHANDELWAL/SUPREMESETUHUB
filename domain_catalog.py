"""Comprehensive AI domain taxonomy and canonical provider coverage."""
from .catalog import list_ai_providers

AI_DOMAIN_DEFINITIONS = {
    "BHARAT_INDIC_AND_REGIONAL_AI": "Indic languages, regional language models, speech and Bharat-first AI.",
    "GLOBAL_FOUNDATION_MODELS": "Hosted foundation models, general-purpose LLMs and multimodal model platforms.",
    "OPEN_MODEL_FAMILIES": "Open-weight model families, checkpoints, model releases and distributions.",
    "NATURAL_LANGUAGE_PROCESSING": "Language understanding, classification, extraction, translation and generation.",
    "COMPUTER_VISION_AND_DOCUMENT_AI": "Visual perception, OCR, document parsing and structured extraction.",
    "SPEECH_AUDIO_AND_VOICE_AI": "Speech recognition, synthesis, voice conversion and audio understanding.",
    "MULTIMODAL_AND_SPATIAL_AI": "Cross-modal reasoning, spatial intelligence and embodied perception.",
    "GENERATIVE_IMAGE_AND_CREATIVE_AI": "Image generation, editing, design and creative workflows.",
    "VIDEO_INTELLIGENCE_AND_GENERATION": "Video understanding, generation, editing and temporal media analysis.",
    "MUSIC_AND_SOUND_GENERATION": "Music composition, sound generation and audio production.",
    "DEVELOPER_AND_CODE_AI": "Code generation, review, debugging and software engineering agents.",
    "AI_AGENTS_AND_MULTI_AGENT_SYSTEMS": "Agents, tools, planning, delegation and multi-agent coordination.",
    "SEARCH_RAG_AND_KNOWLEDGE_RETRIEVAL": "Search, retrieval-augmented generation and knowledge discovery.",
    "EMBEDDINGS_VECTORS_AND_RERANKING": "Embeddings, vector representations, semantic ranking and reranking.",
    "AI_DATA_ENGINEERING_AND_SYNTHETIC_DATA": "AI data pipelines, curation, labeling and synthetic data generation.",
    "MODEL_TRAINING_AND_FINE_TUNING": "Pretraining, fine-tuning, adaptation, distillation and alignment.",
    "INFERENCE_SERVING_AND_MODEL_RUNTIME": "Inference engines, serving, routing, batching and runtime optimization.",
    "AI_COMPUTE_ACCELERATORS_AND_INFRASTRUCTURE": "GPU, accelerator, cloud compute and AI infrastructure.",
    "EDGE_ON_DEVICE_AND_ROBOTICS_AI": "On-device models, edge inference, robotics and autonomous systems.",
    "MLOPS_LLMOPS_AND_OBSERVABILITY": "Model operations, prompt/version management, tracing and observability.",
    "EVALUATION_BENCHMARKING_AND_TESTING": "Model evaluation, benchmark suites, quality testing and red teaming.",
    "AI_SAFETY_SECURITY_GOVERNANCE_AND_PRIVACY": "Safety, moderation, security, governance, privacy and responsible AI.",
    "AI_RESEARCH_AND_SCIENTIFIC_DISCOVERY": "AI research, scientific computing and discovery systems.",
    "HEALTHCARE_AND_LIFE_SCIENCES_AI": "Clinical, medical, biomedical and life-sciences AI.",
    "FINANCE_RISK_AND_FRAUD_AI": "Financial services, risk scoring, compliance and fraud detection.",
    "EDUCATION_AND_LEARNING_AI": "Tutoring, assessment, educational content and learning systems.",
    "AGRICULTURE_FOOD_AND_NATURAL_RESOURCES_AI": "Agriculture, food systems, forestry, water and natural-resource AI.",
    "CLIMATE_ENVIRONMENT_AND_ENERGY_AI": "Climate intelligence, environmental monitoring and energy optimization.",
    "INDUSTRIAL_MANUFACTURING_AND_QUALITY_AI": "Industrial automation, manufacturing, inspection and quality control.",
    "ENTERPRISE_AND_BUSINESS_AI": "Enterprise knowledge, business workflows and productivity intelligence.",
    "LEGAL_COMPLIANCE_AND_PUBLIC_SECTOR_AI": "Legal research, regulatory compliance and public-sector AI.",
    "CYBERSECURITY_AND_THREAT_INTELLIGENCE_AI": "Threat detection, security analytics and cyber defense.",
    "GEOSPATIAL_AND_REMOTE_SENSING_AI": "Geospatial analytics, satellite imagery and remote sensing.",
    "COMMERCE_RETAIL_AND_MARKETING_AI": "Commerce, retail, personalization, advertising and marketing intelligence.",
    "TRANSPORTATION_AND_MOBILITY_AI": "Mobility, logistics, traffic and autonomous transportation.",
    "CONSTRUCTION_ARCHITECTURE_AND_REAL_ESTATE_AI": "Construction, architecture, buildings and real-estate intelligence.",
    "MEDIA_ENTERTAINMENT_AND_GAMING_AI": "Media workflows, entertainment, games and interactive experiences.",
    "HUMAN_RESOURCES_AND_WORKFORCE_AI": "Recruitment, workforce planning and human-capital workflows.",
    "DIGITAL_TWINS_AND_SIMULATION_AI": "Digital twins, synthetic environments and simulation.",
    "SPECIALIZED_AND_EMERGING_AI": "Specialist, cross-domain and emerging AI technologies awaiting finer classification.",
}

_CATEGORY = {
    "ai_provider": "GLOBAL_FOUNDATION_MODELS",
    "agent_framework": "AI_AGENTS_AND_MULTI_AGENT_SYSTEMS",
    "model_family": "OPEN_MODEL_FAMILIES",
    "open_model_family": "OPEN_MODEL_FAMILIES",
    "bharat_ai_research_ecosystem": "BHARAT_INDIC_AND_REGIONAL_AI",
    "enterprise_ai_platform": "ENTERPRISE_AND_BUSINESS_AI",
    "ai_infrastructure": "AI_COMPUTE_ACCELERATORS_AND_INFRASTRUCTURE",
    "creative_ai": "GENERATIVE_IMAGE_AND_CREATIVE_AI",
    "speech_ai": "SPEECH_AUDIO_AND_VOICE_AI",
    "video_ai": "VIDEO_INTELLIGENCE_AND_GENERATION",
    "research_ecosystem": "AI_RESEARCH_AND_SCIENTIFIC_DISCOVERY",
}
_RULES = (
    (("ai4bharat", "bharatgpt", "sarvam", "bhashini", "krutrim", "hanooman", "gnani", "corover"), "BHARAT_INDIC_AND_REGIONAL_AI"),
    (("autogen", "crewai", "langchain", "langgraph", "semantic_kernel", "dspy"), "AI_AGENTS_AND_MULTI_AGENT_SYSTEMS"),
    (("llamaindex", "haystack", "perplexity", "search", "retrieval"), "SEARCH_RAG_AND_KNOWLEDGE_RETRIEVAL"),
    (("embedding", "rerank", "vector"), "EMBEDDINGS_VECTORS_AND_RERANKING"),
    (("assemblyai", "elevenlabs", "speech", "audio", "voice", "sarvam"), "SPEECH_AUDIO_AND_VOICE_AI"),
    (("runway", "video", "hunyuan_video"), "VIDEO_INTELLIGENCE_AND_GENERATION"),
    (("suno", "music", "sound"), "MUSIC_AND_SOUND_GENERATION"),
    (("firefly", "black_forest", "flux", "stable_diffusion", "image"), "GENERATIVE_IMAGE_AND_CREATIVE_AI"),
    (("ollama", "vllm", "groq", "cerebras", "fireworks", "together", "openrouter", "replicate", "litellm"), "INFERENCE_SERVING_AND_MODEL_RUNTIME"),
    (("nvidia", "cloudflare"), "AI_COMPUTE_ACCELERATORS_AND_INFRASTRUCTURE"),
    (("copilot", "databricks", "salesforce", "snowflake", "watsonx", "bedrock", "azure", "joule", "oracle"), "ENTERPRISE_AND_BUSINESS_AI"),
    (("apple_intelligence",), "EDGE_ON_DEVICE_AND_ROBOTICS_AI"),
    (("code", "coding", "developer"), "DEVELOPER_AND_CODE_AI"),
)

def domain_for_provider(provider):
    category = str(provider.get("category", "")).casefold()
    provider_id = str(provider.get("id", "")).casefold()
    if category in _CATEGORY:
        return _CATEGORY[category]
    haystack = category + " " + provider_id
    for needles, domain_id in _RULES:
        if any(token in haystack for token in needles):
            return domain_id
    return "SPECIALIZED_AND_EMERGING_AI"

def list_ai_domain_inventory():
    grouped = {key: [] for key in AI_DOMAIN_DEFINITIONS}
    for provider in list_ai_providers():
        grouped[domain_for_provider(provider)].append(provider)
    return [
        {
            "id": domain_id,
            "name": label,
            "provider_count": len(grouped[domain_id]),
            "providers": [
                {"id": item["id"], "name": item["name"], "category": item["category"]}
                for item in grouped[domain_id]
            ],
        }
        for domain_id, label in AI_DOMAIN_DEFINITIONS.items()
    ]

def ai_domain_summary():
    inventory = list_ai_domain_inventory()
    return {
        "success": True,
        "domain_count": len(inventory),
        "active_domain_count": sum(item["provider_count"] > 0 for item in inventory),
        "provider_count": sum(item["provider_count"] for item in inventory),
        "unclassified_provider_count": next(
            item["provider_count"] for item in inventory
            if item["id"] == "SPECIALIZED_AND_EMERGING_AI"
        ),
        "domains": inventory,
    }
