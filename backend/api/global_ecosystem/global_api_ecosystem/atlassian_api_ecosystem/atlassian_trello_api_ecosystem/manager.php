<?php
declare(strict_types=1);
/** Trello REST API API metadata facade; no HTTP or GraphQL requests. */
final class AtlassianTrelloAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'trello','family_name'=>'Trello REST API','layer'=>'API','official_documentation'=>'https://developer.atlassian.com/cloud/trello/rest/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
