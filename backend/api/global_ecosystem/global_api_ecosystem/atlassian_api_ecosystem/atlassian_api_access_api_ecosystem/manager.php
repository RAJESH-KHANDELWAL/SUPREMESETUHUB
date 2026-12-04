<?php
declare(strict_types=1);
/** Atlassian API Access REST API API metadata facade; no HTTP or GraphQL requests. */
final class AtlassianApiAccessAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'api_access','family_name'=>'Atlassian API Access REST API','layer'=>'API','official_documentation'=>'https://developer.atlassian.com/cloud/admin/api-access/rest/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
