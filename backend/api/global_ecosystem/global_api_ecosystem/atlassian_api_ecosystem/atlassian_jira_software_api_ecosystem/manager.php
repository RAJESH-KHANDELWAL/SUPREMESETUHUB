<?php
declare(strict_types=1);
/** Jira Software Cloud REST API API metadata facade; no HTTP, OAuth, MCP or A2A calls are performed. */
final class AtlassianJiraSoftwareAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'jira_software','family_name'=>'Jira Software Cloud REST API','layer'=>'API','official_documentation'=>'https://developer.atlassian.com/cloud/jira/software/rest/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
