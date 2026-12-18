<?php
declare(strict_types=1);
/** DigitalOcean product CORE metadata facade; no provider calls. */
final class DigitalOceanProductCoreManager {
 public static function metadata(): array { return ['provider'=>'digitalocean','product_id'=>'domains-dns','product_name'=>'Domains and DNS','category'=>'networking','ecosystem_type'=>'core','catalog_only'=>true,'live_connection_verified'=>false]; }
}
