<?php
declare(strict_types=1);
/** Atlassian Rovo MCP Server API metadata facade; no HTTP, OAuth, MCP or A2A calls are performed. */
final class AtlassianRovoMcpAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'rovo_mcp','family_name'=>'Atlassian Rovo MCP Server','layer'=>'API','official_documentation'=>'https://developer.atlassian.com/cloud/rovo-mcp/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
