<?php
declare(strict_types=1);
/** Atlassian Cloud Migration APIs API metadata facade; no HTTP, OAuth, MCP or A2A calls are performed. */
final class AtlassianMigrationApiAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'migration_api','family_name'=>'Atlassian Cloud Migration APIs','layer'=>'API','official_documentation'=>'https://developer.atlassian.com/cloud/','documentation_status'=>'OFFICIAL_INDEX_LISTED_REFERENCE_PENDING','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
