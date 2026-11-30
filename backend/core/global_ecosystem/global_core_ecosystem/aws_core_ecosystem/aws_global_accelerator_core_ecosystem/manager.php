<?php
/** Metadata-only Core registry entry for Global Accelerator. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Global Accelerator",'slug'=>"global_accelerator",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
