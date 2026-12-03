<?php
declare(strict_types=1);
/** DigitalOcean API group metadata facade; does not invoke provider APIs. */
final class DigitalOceanEndpointGroupAPIManager {
 public static function metadata(): array { return ['provider'=>'digitalocean','api_group_id'=>'monitoring','official_group_name'=>'Monitoring','listed_endpoint_count'=>72,'status'=>'legacy_api_available','ecosystem_type'=>'api','catalog_only'=>true,'api_calls_performed'=>0]; }
}
