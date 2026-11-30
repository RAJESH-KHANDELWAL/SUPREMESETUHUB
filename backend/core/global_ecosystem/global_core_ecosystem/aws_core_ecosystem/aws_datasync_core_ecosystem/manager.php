<?php
/** Metadata-only Core registry entry for DataSync. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"DataSync",'slug'=>"datasync",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
