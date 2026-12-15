<?php
declare(strict_types=1);
/** DigitalOcean API group metadata facade; does not invoke provider APIs. */
final class DigitalOceanEndpointGroupAPIManager {
 public static function metadata(): array { return ['provider'=>'digitalocean','api_group_id'=>'harness_runtime_workspaces','official_group_name'=>'Harness Runtime Workspaces','listed_endpoint_count'=>4,'status'=>'public_preview','ecosystem_type'=>'api','catalog_only'=>true,'api_calls_performed'=>0]; }
}
