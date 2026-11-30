<?php
/** Metadata-only Core registry entry for Elastic Disaster Recovery. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Elastic Disaster Recovery",'slug'=>"drs",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
