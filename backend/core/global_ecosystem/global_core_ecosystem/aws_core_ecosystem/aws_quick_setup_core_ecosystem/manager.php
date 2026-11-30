<?php
/** Metadata-only Core registry entry for Quick Setup. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Quick Setup",'slug'=>"quick_setup",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
