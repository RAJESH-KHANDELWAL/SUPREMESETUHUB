<?php
/** authentication metadata for SonarQube Developer API. */
function get_sonarqube_developer_api_authentication_metadata(): array { return ['schema_version' => '1.0.0', 'ecosystem_id' => 'GLOBAL-DEVELOPER-SONARQUBE-AUTHENTICATION-API', 'provider_id' => 'sonarqube', 'module_id' => 'authentication', 'layer' => 'API', 'responsibility' => 'Authentication mechanism metadata; no OAuth flow or token exchange is enabled.', 'implementation_status' => 'METADATA_ONLY', 'integration_status' => 'NOT_CONFIGURED', 'network_calls_enabled' => false]; }
