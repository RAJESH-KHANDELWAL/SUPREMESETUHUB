"""Official Cohere inventory snapshot (2026-12-01)."""
SOURCE_DATE="2026-12-01"
SOURCES={"products":"https://cohere.com/products","models":"https://docs.cohere.com/docs/models","api":"https://docs.cohere.com/reference/about","platforms":"https://docs.cohere.com/docs/get-started-installation"}
PRODUCTS=["North","Compass","Command","Embed","Rerank","Parse","Cohere Transcribe"]
MODEL_FAMILIES={
"command":["command-a-plus-05-2026","command-a-03-2025","command-r7b-12-2024","command-a-translate-08-2025","command-a-reasoning-08-2025","command-a-vision-07-2025","command-r-08-2024","command-r-plus-08-2024"],
"north":["north-small-translate-1.0","north-mini-code-1.0"],
"embed":["embed-v5.0-pro","embed-v5.0-fast","embed-v4.0","embed-english-v3.0","embed-english-light-v3.0","embed-multilingual-v3.0","embed-multilingual-light-v3.0"],
"rerank":["rerank-v5.0-pro","rerank-v5.0-fast","rerank-v4.0-pro","rerank-v4.0-fast","rerank-v3.5","rerank-english-v3.0","rerank-multilingual-v3.0"],
"parse":["parse-v5.0"],"transcribe":["cohere-transcribe-03-2026","cohere-transcribe-arabic-07-2026"],
"aya":["tiny-aya-global","tiny-aya-earth","tiny-aya-fire","tiny-aya-water","c4ai-aya-expanse-32b","c4ai-aya-vision-32b"]}
API_ENDPOINTS=[
{"name":"Chat","method":"POST","path":"/v2/chat","url":"https://docs.cohere.com/v2/reference/chat"},
{"name":"Embed","method":"POST","path":"/v2/embed","url":"https://docs.cohere.com/reference/embed"},
{"name":"Rerank","method":"POST","path":"/v2/rerank","url":"https://docs.cohere.com/reference/rerank"},
{"name":"Parse","method":"POST","path":"/v2/parse","url":"https://docs.cohere.com/v2/reference/parse"},
{"name":"Audio Transcriptions","method":"POST","path":"/v2/audio/transcriptions","url":"https://docs.cohere.com/reference/create-audio-transcription"},
{"name":"Models","method":"GET","path":"/v1/models","url":"https://docs.cohere.com/reference/list-models"}]
PRODUCT_API_MAPPING={"North":["Chat"],"Compass":["Embed","Rerank","Parse"],"Command":["Chat"],"Embed":["Embed"],"Rerank":["Rerank"],"Parse":["Parse"],"Cohere Transcribe":["Audio Transcriptions"],"Aya":["Chat"]}
LEGACY_API_FAMILIES=[{"name":"Classify","method":"POST","path":"/v1/classify","status":"deprecated"},{"name":"Tokenize","method":"POST","path":"/v1/tokenize","status":"legacy-v1"}]
ACCESS_PLATFORMS=["Cohere Platform","Model Vault","Private Deployments","Amazon Bedrock","Amazon SageMaker","Microsoft Azure AI Foundry","Oracle OCI Generative AI Service","OpenRouter"]
SDK_LANGUAGES=["Python","TypeScript","Java","Go"]
def get_catalog():
 return {"source_date":SOURCE_DATE,"sources":dict(SOURCES),"products":list(PRODUCTS),"product_count":len(PRODUCTS),"model_families":{k:list(v) for k,v in MODEL_FAMILIES.items()},"model_count":sum(map(len,MODEL_FAMILIES.values())),"api_endpoints":[dict(x) for x in API_ENDPOINTS],"api_endpoint_count":len(API_ENDPOINTS),"product_api_mapping":{k:list(v) for k,v in PRODUCT_API_MAPPING.items()},"legacy_api_families":[dict(x) for x in LEGACY_API_FAMILIES],"access_platforms":list(ACCESS_PLATFORMS),"sdk_languages":list(SDK_LANGUAGES)}
