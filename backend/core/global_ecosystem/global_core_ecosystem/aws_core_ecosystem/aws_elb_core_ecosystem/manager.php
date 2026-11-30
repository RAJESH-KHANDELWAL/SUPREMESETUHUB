<?php
/** Metadata-only Core registry entry for Elastic Load Balancing. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Elastic Load Balancing",'slug'=>"elb",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
