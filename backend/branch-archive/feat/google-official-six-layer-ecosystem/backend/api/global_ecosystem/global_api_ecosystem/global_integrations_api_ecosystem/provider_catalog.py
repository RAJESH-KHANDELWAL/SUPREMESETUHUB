"""Provider-family inventory for GLOBAL INTEGRATIONS API ECOSYSTEM."""
PROVIDERS = (
    {"id":"google","name":"Google","catalog_path":"google_integrations_api_ecosystem"},
    {"id":"aws","name":"Amazon Web Services","catalog_path":"aws_integrations_api_ecosystem"},
    {"id":"microsoft","name":"Microsoft","catalog_path":"microsoft_integrations_api_ecosystem"},
    {"id":"apple","name":"Apple","catalog_path":"apple_integrations_api_ecosystem"},
    {"id":"cloudflare","name":"Cloudflare","catalog_path":"global_cloud_integrations_api_ecosystem"},
    {"id":"github","name":"GitHub","catalog_path":"developer_api_integrations_api_ecosystem"},
    {"id":"stripe","name":"Stripe","catalog_path":"payments_banking_finance_integrations_api_ecosystem"},
    {"id":"india_digital_services","name":"India Digital Services","catalog_path":"india_integrations_api_ecosystem"},
    {"id":"self_hosted","name":"Self-hosted / Custom Provider","catalog_path":"developer_api_integrations_api_ecosystem"},
)

def get_provider_catalog():
    return [dict(item) for item in PROVIDERS]
