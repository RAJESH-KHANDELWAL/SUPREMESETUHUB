<?php
/** Metadata-only Core registry entry for Connect Health. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Connect Health",'slug'=>"connecthealth",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
