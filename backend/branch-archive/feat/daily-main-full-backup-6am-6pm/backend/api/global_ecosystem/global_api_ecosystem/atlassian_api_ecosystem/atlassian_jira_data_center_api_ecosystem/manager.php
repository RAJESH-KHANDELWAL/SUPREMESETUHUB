<?php
declare(strict_types=1);
/** Jira Data Center REST API API metadata facade; no HTTP requests are performed. */
final class AtlassianJiraDataCenterAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'jira_data_center','family_name'=>'Jira Data Center REST API','layer'=>'API','platform'=>'DATA_CENTER','official_documentation'=>'https://developer.atlassian.com/server/jira/platform/rest/v11002/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
