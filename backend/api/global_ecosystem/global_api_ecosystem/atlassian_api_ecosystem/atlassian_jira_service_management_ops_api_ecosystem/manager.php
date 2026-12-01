<?php
declare(strict_types=1);
/** Jira Service Management Operations REST API API metadata facade; no HTTP, OAuth, MCP or A2A calls are performed. */
final class AtlassianJiraServiceManagementOpsAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'jira_service_management_ops','family_name'=>'Jira Service Management Operations REST API','layer'=>'API','official_documentation'=>'https://developer.atlassian.com/cloud/jira/service-desk-ops/rest/v2/intro/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
