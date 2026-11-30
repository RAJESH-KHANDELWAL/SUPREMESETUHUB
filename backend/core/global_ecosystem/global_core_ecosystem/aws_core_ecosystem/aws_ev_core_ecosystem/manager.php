<?php
/** Metadata-only Core registry entry for EventBridge. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"EventBridge",'slug'=>"ev",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
