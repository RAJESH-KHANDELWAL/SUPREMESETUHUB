<?php
declare(strict_types=1);
/** Atlassian Platform GraphQL API API metadata facade; no HTTP, OAuth, MCP or A2A calls are performed. */
final class AtlassianAtlassianGraphqlAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'atlassian_graphql','family_name'=>'Atlassian Platform GraphQL API','layer'=>'API','official_documentation'=>'https://developer.atlassian.com/platform/atlassian-graphql-api/graphql/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
