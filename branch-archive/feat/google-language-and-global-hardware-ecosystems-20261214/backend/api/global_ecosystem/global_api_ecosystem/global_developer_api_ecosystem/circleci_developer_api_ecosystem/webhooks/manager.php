<?php
/** webhooks metadata for CircleCI Developer API. */
function get_circleci_developer_api_webhooks_metadata(): array { return ['schema_version' => '1.0.0', 'ecosystem_id' => 'GLOBAL-DEVELOPER-CIRCLECI-WEBHOOKS-API', 'provider_id' => 'circleci', 'module_id' => 'webhooks', 'layer' => 'API', 'responsibility' => 'webhooks integration contract metadata for CircleCI; provider-specific endpoints and schemas require verification.', 'implementation_status' => 'METADATA_ONLY', 'integration_status' => 'NOT_CONFIGURED', 'network_calls_enabled' => false]; }
