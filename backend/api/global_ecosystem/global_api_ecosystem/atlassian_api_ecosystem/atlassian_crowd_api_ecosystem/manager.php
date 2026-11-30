<?php
declare(strict_types=1);
/** Crowd Data Center REST API metadata facade; no HTTP requests are performed. */
final class AtlassianCrowdAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'crowd','family_name'=>'Crowd Data Center REST API','layer'=>'API','platform'=>'DATA_CENTER','official_documentation'=>'https://developer.atlassian.com/server/crowd/rest/v700/intro/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','lifecycle_status'=>'DATA_CENTER_LIFECYCLE_REQUIRES_VERSION_CHECK','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
