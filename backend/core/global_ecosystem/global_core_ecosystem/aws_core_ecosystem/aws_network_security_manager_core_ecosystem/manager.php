<?php
/** Metadata-only Core registry entry for Network Security Manager. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Network Security Manager",'slug'=>"network_security_manager",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
