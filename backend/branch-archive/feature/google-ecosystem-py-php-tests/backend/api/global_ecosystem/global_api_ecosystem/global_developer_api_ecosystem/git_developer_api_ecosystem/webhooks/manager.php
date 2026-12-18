<?php
/** webhooks metadata for Git Developer API. */
function get_git_developer_api_webhooks_metadata(): array { return ['schema_version' => '1.0.0', 'ecosystem_id' => 'GLOBAL-DEVELOPER-GIT-WEBHOOKS-API', 'provider_id' => 'git', 'module_id' => 'webhooks', 'layer' => 'API', 'responsibility' => 'webhooks integration contract metadata for Git; provider-specific endpoints and schemas require verification.', 'implementation_status' => 'METADATA_ONLY', 'integration_status' => 'NOT_CONFIGURED', 'network_calls_enabled' => false]; }
