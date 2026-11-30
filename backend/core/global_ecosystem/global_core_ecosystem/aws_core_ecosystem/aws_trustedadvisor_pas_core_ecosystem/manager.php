<?php
/** Metadata-only Core registry entry for Trusted Advisor API. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Trusted Advisor API",'slug'=>"trustedadvisor_pas",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
