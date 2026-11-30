<?php
/** Metadata-only Core registry entry for Detective. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Detective",'slug'=>"detective",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
