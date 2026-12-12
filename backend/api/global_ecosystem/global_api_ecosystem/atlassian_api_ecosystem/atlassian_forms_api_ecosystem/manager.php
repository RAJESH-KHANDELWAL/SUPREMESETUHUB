<?php
declare(strict_types=1);
/** Forms REST API API metadata facade; no HTTP, OAuth, MCP or A2A calls are performed. */
final class AtlassianFormsAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'forms','family_name'=>'Forms REST API','layer'=>'API','official_documentation'=>'https://developer.atlassian.com/cloud/forms/rest/intro','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
