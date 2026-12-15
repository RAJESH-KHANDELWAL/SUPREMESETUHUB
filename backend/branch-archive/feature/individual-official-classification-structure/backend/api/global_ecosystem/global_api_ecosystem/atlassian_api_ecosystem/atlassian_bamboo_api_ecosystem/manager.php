<?php
declare(strict_types=1);
/** Bamboo Data Center REST API API metadata facade; no HTTP requests are performed. */
final class AtlassianBambooAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'bamboo','family_name'=>'Bamboo Data Center REST API','layer'=>'API','platform'=>'DATA_CENTER','official_documentation'=>'https://developer.atlassian.com/server/bamboo/rest/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
