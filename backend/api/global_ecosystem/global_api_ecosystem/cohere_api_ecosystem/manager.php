<?php
declare(strict_types=1);
/** Metadata-only Cohere API root manager. */
final class CohereApiManager { public static function getCatalog(): array { return [
'provider_id'=>'cohere','api_version'=>'v2','status'=>'DOCUMENTED_CATALOG_ONLY','documented_endpoint_count'=>6,'live_connection_verified'=>false,
'api_families'=>['CHAT'=>'backend/api/global_ecosystem/global_api_ecosystem/cohere_api_ecosystem/cohere_command_api_ecosystem','EMBED'=>'backend/api/global_ecosystem/global_api_ecosystem/cohere_api_ecosystem/cohere_embed_api_ecosystem','RERANK'=>'backend/api/global_ecosystem/global_api_ecosystem/cohere_api_ecosystem/cohere_rerank_api_ecosystem','PARSE'=>'backend/api/global_ecosystem/global_api_ecosystem/cohere_api_ecosystem/cohere_parse_api_ecosystem','AUDIO_TRANSCRIPTIONS'=>'backend/api/global_ecosystem/global_api_ecosystem/cohere_api_ecosystem/cohere_audio_transcriptions_api_ecosystem','MODELS'=>'backend/api/global_ecosystem/global_api_ecosystem/cohere_api_ecosystem/cohere_models_api_ecosystem'],
'legacy_families'=>['CLASSIFY','TOKENIZE']]; } }
