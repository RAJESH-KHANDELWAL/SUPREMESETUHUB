<?php
/** Metadata-only Core registry entry for ElastiCache. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"ElastiCache",'slug'=>"elasticache_service",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
