<?php
/** webhooks metadata for SonarQube Developer API. */
function get_sonarqube_developer_api_webhooks_metadata(): array { return ['schema_version' => '1.0.0', 'ecosystem_id' => 'GLOBAL-DEVELOPER-SONARQUBE-WEBHOOKS-API', 'provider_id' => 'sonarqube', 'module_id' => 'webhooks', 'layer' => 'API', 'responsibility' => 'webhooks integration contract metadata for SonarQube; provider-specific endpoints and schemas require verification.', 'implementation_status' => 'METADATA_ONLY', 'integration_status' => 'NOT_CONFIGURED', 'network_calls_enabled' => false]; }
