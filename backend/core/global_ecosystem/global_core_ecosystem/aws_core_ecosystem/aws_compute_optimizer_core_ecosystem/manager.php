<?php
/** Metadata-only Core registry entry for Compute Optimizer. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Compute Optimizer",'slug'=>"compute_optimizer",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
