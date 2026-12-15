<?php
declare(strict_types=1);
/** Forge Platform APIs and Runtime API metadata facade; no HTTP, OAuth, MCP or A2A calls are performed. */
final class AtlassianForgePlatformAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'forge_platform','family_name'=>'Forge Platform APIs and Runtime','layer'=>'API','official_documentation'=>'https://developer.atlassian.com/platform/forge/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
