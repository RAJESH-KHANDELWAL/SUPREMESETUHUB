<?php
declare(strict_types=1);
/** Opsgenie REST API API metadata facade; no HTTP or GraphQL requests. */
final class AtlassianOpsgenieAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'opsgenie','family_name'=>'Opsgenie REST API','layer'=>'API','official_documentation'=>'https://docs.opsgenie.com/docs/api-overview','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
