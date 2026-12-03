<?php
declare(strict_types=1);
/** DigitalOcean API group metadata facade; does not invoke provider APIs. */
final class DigitalOceanEndpointGroupAPIManager {
 public static function metadata(): array { return ['provider'=>'digitalocean','api_group_id'=>'partner_network_connect','official_group_name'=>'Partner Network Connect','listed_endpoint_count'=>9,'status'=>'documented','ecosystem_type'=>'api','catalog_only'=>true,'api_calls_performed'=>0]; }
}
