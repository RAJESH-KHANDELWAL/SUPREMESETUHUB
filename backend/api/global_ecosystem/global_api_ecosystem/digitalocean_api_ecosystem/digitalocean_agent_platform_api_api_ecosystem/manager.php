<?php
declare(strict_types=1);
/** DigitalOcean API group metadata facade; does not invoke provider APIs. */
final class DigitalOceanEndpointGroupAPIManager {
 public static function metadata(): array { return ['provider'=>'digitalocean','api_group_id'=>'agent_platform_api','official_group_name'=>'Agent Platform API','listed_endpoint_count'=>144,'status'=>'documented','ecosystem_type'=>'api','catalog_only'=>true,'api_calls_performed'=>0]; }
}
