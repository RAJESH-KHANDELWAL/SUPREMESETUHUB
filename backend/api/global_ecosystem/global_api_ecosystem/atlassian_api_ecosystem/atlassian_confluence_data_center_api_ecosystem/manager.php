<?php
declare(strict_types=1);
/** Confluence Data Center REST API API metadata facade; no HTTP requests are performed. */
final class AtlassianConfluenceDataCenterAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'confluence_data_center','family_name'=>'Confluence Data Center REST API','layer'=>'API','platform'=>'DATA_CENTER','official_documentation'=>'https://developer.atlassian.com/server/confluence/rest/v1100/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
