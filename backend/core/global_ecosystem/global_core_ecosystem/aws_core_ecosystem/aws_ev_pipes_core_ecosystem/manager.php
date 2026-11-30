<?php
/** Metadata-only Core registry entry for EventBridge Pipes. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"EventBridge Pipes",'slug'=>"ev_pipes",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
