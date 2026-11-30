<?php
/** Metadata-only Core registry entry for Lake Formation. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Lake Formation",'slug'=>"lake_formation",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
