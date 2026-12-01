"""Canonical Cohere API ecosystem manager; metadata only."""
from .cohere_api_ecosystem import get_cohere_api_ecosystem
FAMILY_PATHS = {
 "CHAT":"backend/api/global_ecosystem/global_api_ecosystem/cohere_api_ecosystem/cohere_command_api_ecosystem","EMBED":"backend/api/global_ecosystem/global_api_ecosystem/cohere_api_ecosystem/cohere_embed_api_ecosystem",
 "RERANK":"backend/api/global_ecosystem/global_api_ecosystem/cohere_api_ecosystem/cohere_rerank_api_ecosystem","PARSE":"backend/api/global_ecosystem/global_api_ecosystem/cohere_api_ecosystem/cohere_parse_api_ecosystem",
 "AUDIO_TRANSCRIPTIONS":"backend/api/global_ecosystem/global_api_ecosystem/cohere_api_ecosystem/cohere_audio_transcriptions_api_ecosystem",
 "MODELS":"backend/api/global_ecosystem/global_api_ecosystem/cohere_api_ecosystem/cohere_models_api_ecosystem"}
def get_manager():
 data=get_cohere_api_ecosystem(); data["package_paths"]=dict(FAMILY_PATHS); data["manager"]="CohereApiManager"; data["documented_endpoint_count"]=6; data["legacy_families"]=["CLASSIFY","TOKENIZE"]; return data
class CohereApiManager:
 def get_catalog(self): return get_manager()
