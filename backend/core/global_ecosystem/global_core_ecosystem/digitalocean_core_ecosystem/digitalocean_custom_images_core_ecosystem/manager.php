<?php
declare(strict_types=1);
/** DigitalOcean product CORE metadata facade; no provider calls. */
final class DigitalOceanProductCoreManager {
 public static function metadata(): array { return ['provider'=>'digitalocean','product_id'=>'custom-images','product_name'=>'Custom Images','category'=>'containers_and_images','ecosystem_type'=>'core','catalog_only'=>true,'live_connection_verified'=>false]; }
}
