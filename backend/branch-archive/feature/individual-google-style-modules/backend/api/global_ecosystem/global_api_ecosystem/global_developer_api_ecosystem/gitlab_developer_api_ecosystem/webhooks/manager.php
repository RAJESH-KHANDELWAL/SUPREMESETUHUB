<?php
/** webhooks metadata for GitLab Developer API. */
function get_gitlab_developer_api_webhooks_metadata(): array { return ['schema_version' => '1.0.0', 'ecosystem_id' => 'GLOBAL-DEVELOPER-GITLAB-WEBHOOKS-API', 'provider_id' => 'gitlab', 'module_id' => 'webhooks', 'layer' => 'API', 'responsibility' => 'webhooks integration contract metadata for GitLab; provider-specific endpoints and schemas require verification.', 'implementation_status' => 'METADATA_ONLY', 'integration_status' => 'NOT_CONFIGURED', 'network_calls_enabled' => false]; }
