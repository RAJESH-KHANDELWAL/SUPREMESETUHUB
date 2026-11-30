<?php
/** Metadata-only Core registry entry for Verified Access. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Verified Access",'slug'=>"verified_access_service",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
