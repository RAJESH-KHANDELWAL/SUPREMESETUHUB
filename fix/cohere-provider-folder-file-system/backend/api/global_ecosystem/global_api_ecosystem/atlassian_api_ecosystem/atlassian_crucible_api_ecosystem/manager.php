<?php
declare(strict_types=1);
/** Crucible REST API metadata facade; no HTTP requests are performed. */
final class AtlassianCrucibleAPIManager {
 public static function catalog(): array { return ['provider'=>'atlassian','family_id'=>'crucible','family_name'=>'Crucible REST API','layer'=>'API','platform'=>'DATA_CENTER','official_documentation'=>'https://docs.atlassian.com/fisheye-crucible/latest/wadl/crucible.html','documentation_status'=>'OFFICIAL_DOCUMENTATION_INDEXED','lifecycle_status'=>'END_OF_SALE_END_OF_SUPPORT_SCHEDULED','end_of_sales_date'=>'2025-05-13','end_of_support_date'=>'2028-05-15','live_connection_verified'=>false,'api_calls_performed'=>0]; }
}
