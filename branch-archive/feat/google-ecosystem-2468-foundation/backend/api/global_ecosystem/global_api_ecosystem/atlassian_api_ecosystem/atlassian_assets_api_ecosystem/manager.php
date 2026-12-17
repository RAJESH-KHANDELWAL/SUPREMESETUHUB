<?php
declare(strict_types=1);
/** Assets / CMDB REST API API metadata facade; no HTTP or GraphQL requests. */
final class AtlassianAssetsAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'assets','family_name'=>'Assets / CMDB REST API','layer'=>'API','official_documentation'=>'https://developer.atlassian.com/cloud/assets/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
