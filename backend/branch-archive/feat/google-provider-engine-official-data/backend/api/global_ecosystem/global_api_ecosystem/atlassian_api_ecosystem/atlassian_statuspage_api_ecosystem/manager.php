<?php
declare(strict_types=1);
/** Statuspage REST API API metadata facade; no HTTP or GraphQL requests. */
final class AtlassianStatuspageAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'statuspage','family_name'=>'Statuspage REST API','layer'=>'API','official_documentation'=>'https://developer.statuspage.io/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
