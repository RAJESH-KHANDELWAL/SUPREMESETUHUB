# Global AI provider package reconciliation

## Canonical identity rule

The runtime registry at `backend/global_ecosystem/global_ai_ecosystem/providers.py` remains authoritative for the 68 runtime entries. The Core provider catalog and this reconciliation report must use its canonical IDs. A package alias is not an additional provider.

## Duplicate/alias groups requiring controlled migration

| Canonical identity | Existing package aliases to reconcile |
|---|---|
| OpenAI / ChatGPT | `openai_ai_core_ecosystem`, `openai_chatgpt_core_ecosystem` |
| Google Gemini | `google_ai_core_ecosystem`, `google_gemini_core_ecosystem` |
| AWS Bedrock | `aws_ai_core_ecosystem`, `aws_bedrock_core_ecosystem` |
| Anthropic Claude | `anthropic_ai_core_ecosystem`, `anthropic_claude_core_ecosystem` |
| Cohere | `cohere_ai_core_ecosystem`, `cohere_core_ecosystem` |
| DeepSeek | `deepseek_ai_core_ecosystem`, `deepseek_core_ecosystem` |
| Hugging Face | `huggingface_ai_core_ecosystem`, `huggingface_core_ecosystem` |
| IBM watsonx | `ibm_ai_core_ecosystem`, `ibm_watsonx_core_ecosystem` |
| Microsoft AI | `microsoft_ai_core_ecosystem`, `microsoft_azure_ai_core_ecosystem`, `microsoft_copilot_core_ecosystem` |
| Mistral AI | `mistral_ai_core_ecosystem`, `mistral_core_ecosystem` |
| Oracle OCI AI | `oracle_ai_core_ecosystem`, `oracle_cloud_ai_core_ecosystem` |

These folders are not deleted or renamed by this change. Before a later migration, inspect imports, manifests, tests and references; preserve compatibility imports and move ownership in a dedicated change.

## Non-provider / adjacent directories

Folders named for hosting, payments, advertising, creator platforms or adult-content brands are not canonical AI providers merely because their folder names contain `ai`. Existing adjacent folders remain untouched in this change and are excluded from canonical provider totals. Any genuine AI product must be independently evidenced and registered under its actual provider identity.

## Classification

Runtime entries include distinct kinds: model/API vendors, model families, agent frameworks, inference/serving infrastructure and enterprise platforms. Counts must be reported by kind; do not present the combined runtime registry count as a count of API vendors.
