<?php
/** webhooks metadata for Jenkins Developer API. */
function get_jenkins_developer_api_webhooks_metadata(): array { return ['schema_version' => '1.0.0', 'ecosystem_id' => 'GLOBAL-DEVELOPER-JENKINS-WEBHOOKS-API', 'provider_id' => 'jenkins', 'module_id' => 'webhooks', 'layer' => 'API', 'responsibility' => 'webhooks integration contract metadata for Jenkins; provider-specific endpoints and schemas require verification.', 'implementation_status' => 'METADATA_ONLY', 'integration_status' => 'NOT_CONFIGURED', 'network_calls_enabled' => false]; }
