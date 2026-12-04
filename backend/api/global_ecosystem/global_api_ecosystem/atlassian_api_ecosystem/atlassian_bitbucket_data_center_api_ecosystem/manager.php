<?php
declare(strict_types=1);
/** Bitbucket Data Center REST API API metadata facade; no HTTP requests are performed. */
final class AtlassianBitbucketDataCenterAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'bitbucket_data_center','family_name'=>'Bitbucket Data Center REST API','layer'=>'API','platform'=>'DATA_CENTER','official_documentation'=>'https://developer.atlassian.com/server/bitbucket/rest/v811/','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
