<?php
declare(strict_types=1);
/** DigitalOcean API group metadata facade; does not invoke provider APIs. */
final class DigitalOceanEndpointGroupAPIManager {
 public static function metadata(): array { return ['provider'=>'digitalocean','api_group_id'=>'vpc_routes','official_group_name'=>'VPC Routes','listed_endpoint_count'=>5,'status'=>'public_preview','ecosystem_type'=>'api','catalog_only'=>true,'api_calls_performed'=>0]; }
}
