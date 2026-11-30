<?php
/** Metadata-only Core registry entry for Amazon EMR. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Amazon EMR",'slug'=>"emr",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
