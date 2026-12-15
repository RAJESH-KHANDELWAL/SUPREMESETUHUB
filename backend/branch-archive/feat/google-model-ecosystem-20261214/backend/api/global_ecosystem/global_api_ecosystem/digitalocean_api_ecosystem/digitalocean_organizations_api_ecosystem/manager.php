<?php
declare(strict_types=1);
/** DigitalOcean API group metadata facade; does not invoke provider APIs. */
final class DigitalOceanEndpointGroupAPIManager {
 public static function metadata(): array { return ['provider'=>'digitalocean','api_group_id'=>'organizations','official_group_name'=>'Organizations','listed_endpoint_count'=>2,'status'=>'documented','ecosystem_type'=>'api','catalog_only'=>true,'api_calls_performed'=>0]; }
}
