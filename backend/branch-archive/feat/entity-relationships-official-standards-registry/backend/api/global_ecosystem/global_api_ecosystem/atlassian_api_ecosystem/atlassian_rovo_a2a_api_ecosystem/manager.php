<?php
declare(strict_types=1);
/** Atlassian Rovo A2A Gateway API metadata facade; no HTTP, OAuth, MCP or A2A calls are performed. */
final class AtlassianRovoA2aAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'rovo_a2a','family_name'=>'Atlassian Rovo A2A Gateway','layer'=>'API','official_documentation'=>'https://developer.atlassian.com/cloud/rovo-a2a/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
