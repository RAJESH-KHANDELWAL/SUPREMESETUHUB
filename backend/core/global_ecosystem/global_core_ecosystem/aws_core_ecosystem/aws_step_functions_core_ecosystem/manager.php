<?php
/** Metadata-only Core registry entry for Step Functions. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Step Functions",'slug'=>"step_functions",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
