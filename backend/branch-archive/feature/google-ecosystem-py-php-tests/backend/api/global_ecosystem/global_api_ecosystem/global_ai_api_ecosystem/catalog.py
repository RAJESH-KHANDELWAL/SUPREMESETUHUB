"""Canonical declarative API catalogue backed by official_provider_inventory.json."""
import json
from pathlib import Path
_PATH = Path(__file__).with_name("official_provider_inventory.json")
def _load():
    data = json.loads(_PATH.read_text(encoding="utf-8"))
    records = data.get("provider_records")
    if not isinstance(records, list):
        raise ValueError("GLOBAL_AI_API_PROVIDER_INVENTORY_INVALID")
    ids = [item.get("provider_id") for item in records]
    if len(ids) != len(set(ids)) or any(not isinstance(x, str) or not x for x in ids):
        raise ValueError("GLOBAL_AI_API_PROVIDER_IDS_INVALID")
    return records
PROVIDERS = tuple(_load())
CAPABILITIES = (
 {"capability_id":"text_generation","name":"Text generation","modality":"text"},
 {"capability_id":"reasoning","name":"Reasoning","modality":"text"},
 {"capability_id":"vision","name":"Image and visual understanding","modality":"image"},
 {"capability_id":"image_generation","name":"Image generation and editing","modality":"image"},
 {"capability_id":"audio_input","name":"Audio understanding and transcription","modality":"audio"},
 {"capability_id":"audio_output","name":"Speech and audio generation","modality":"audio"},
 {"capability_id":"video","name":"Video understanding and generation","modality":"video"},
 {"capability_id":"embeddings","name":"Embeddings","modality":"vector"},
 {"capability_id":"reranking","name":"Semantic reranking","modality":"vector"},
 {"capability_id":"code","name":"Code generation and analysis","modality":"code"},
 {"capability_id":"document_intelligence","name":"Document intelligence","modality":"document"},
 {"capability_id":"agents","name":"Agent and tool orchestration","modality":"workflow"},
 {"capability_id":"moderation","name":"Safety moderation","modality":"safety"},
 {"capability_id":"fine_tuning","name":"Model fine-tuning","modality":"training"},
 {"capability_id":"evaluation","name":"Model evaluation","modality":"quality"},
)
SERVICES = (
 {"service_id":"inference","name":"Model inference","description":"Provider-neutral inference contract.","status":"CONTRACT_DEFINED"},
 {"service_id":"embeddings","name":"Embedding service","description":"Vector generation contract.","status":"CONTRACT_DEFINED"},
 {"service_id":"reranking","name":"Reranking service","description":"Relevance scoring contract.","status":"CONTRACT_DEFINED"},
 {"service_id":"image-generation","name":"Image generation","description":"Image generation contract.","status":"CONTRACT_DEFINED"},
 {"service_id":"audio","name":"Audio service","description":"Speech and audio contract.","status":"CONTRACT_DEFINED"},
 {"service_id":"video","name":"Video service","description":"Video understanding and generation contract.","status":"CONTRACT_DEFINED"},
 {"service_id":"document-ai","name":"Document intelligence","description":"Document parsing and extraction contract.","status":"CONTRACT_DEFINED"},
 {"service_id":"agent-orchestration","name":"Agent orchestration","description":"Agent workflow contract; runtime disabled.","status":"CONTRACT_DEFINED"},
 {"service_id":"model-evaluation","name":"Model evaluation","description":"Quality and performance evaluation contract.","status":"CONTRACT_DEFINED"},
 {"service_id":"moderation","name":"Safety moderation","description":"Input/output screening contract.","status":"CONTRACT_DEFINED"},
)
TOOLS = (
 {"tool_id":"structured-output","name":"Structured output","purpose":"Validate responses against schemas.","status":"SPECIFIED_NOT_EXECUTABLE"},
 {"tool_id":"function-calling","name":"Function calling","purpose":"Represent typed tool calls.","status":"SPECIFIED_NOT_EXECUTABLE"},
 {"tool_id":"prompt-templates","name":"Prompt templates","purpose":"Version prompts.","status":"SPECIFIED_NOT_EXECUTABLE"},
 {"tool_id":"retrieval","name":"Retrieval","purpose":"Connect workflows to indexed knowledge.","status":"SPECIFIED_NOT_EXECUTABLE"},
 {"tool_id":"file-processing","name":"File processing","purpose":"Prepare documents and media.","status":"SPECIFIED_NOT_EXECUTABLE"},
 {"tool_id":"web-search","name":"Web search","purpose":"Controlled external retrieval.","status":"SPECIFIED_NOT_EXECUTABLE"},
 {"tool_id":"code-execution","name":"Code execution","purpose":"Sandbox boundary.","status":"SPECIFIED_NOT_EXECUTABLE"},
 {"tool_id":"safety-guardrails","name":"Safety guardrails","purpose":"Apply safety checks.","status":"SPECIFIED_NOT_EXECUTABLE"},
 {"tool_id":"token-usage","name":"Token usage","purpose":"Normalize usage and cost metadata.","status":"SPECIFIED_NOT_EXECUTABLE"},
)
INTEGRATIONS = (
 {"integration_id":"provider-adapters","name":"AI provider adapters","target":"Model and cloud AI providers","status":"PLANNED_NOT_CONNECTED"},
 {"integration_id":"vector-databases","name":"Vector databases","target":"Vector storage and retrieval","status":"PLANNED_NOT_CONNECTED"},
 {"integration_id":"object-storage","name":"Object storage","target":"Document and media assets","status":"PLANNED_NOT_CONNECTED"},
 {"integration_id":"secrets-management","name":"Secrets management","target":"Managed secrets","status":"PLANNED_NOT_CONNECTED"},
 {"integration_id":"observability","name":"AI observability","target":"Logs, traces, latency, tokens and cost","status":"PLANNED_NOT_CONNECTED"},
 {"integration_id":"workflow-runtime","name":"Workflow runtime","target":"Async jobs and agents","status":"PLANNED_NOT_CONNECTED"},
)
ARCHITECTURE = (
 {"layer":"catalog","responsibility":"Provider and capability metadata."},
 {"layer":"contracts","responsibility":"Typed provider-neutral request/response contracts."},
 {"layer":"adapters","responsibility":"Provider-specific clients and transport."},
 {"layer":"orchestration","responsibility":"Routing, retries, fallbacks and agents."},
 {"layer":"governance","responsibility":"Credentials, privacy, policy and audit."},
 {"layer":"observability","responsibility":"Health, latency, errors, usage and cost."},
)
MODEL_REGISTRY = {"items":[],"status":"DYNAMIC_DISCOVERY_NOT_CONFIGURED","note":"Model IDs require configured and verified provider adapters."}
