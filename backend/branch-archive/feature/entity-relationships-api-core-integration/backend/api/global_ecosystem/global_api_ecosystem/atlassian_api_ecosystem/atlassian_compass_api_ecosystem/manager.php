<?php
declare(strict_types=1);
/** Compass GraphQL API API metadata facade; no HTTP or GraphQL requests. */
final class AtlassianCompassAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'compass','family_name'=>'Compass GraphQL API','layer'=>'API','official_documentation'=>'https://developer.atlassian.com/cloud/compass/graphql/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
