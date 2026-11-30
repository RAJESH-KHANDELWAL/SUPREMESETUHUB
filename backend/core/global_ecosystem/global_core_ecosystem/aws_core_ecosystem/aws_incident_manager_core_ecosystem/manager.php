<?php
/** Metadata-only Core registry entry for Incident Manager. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Incident Manager",'slug'=>"incident_manager",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
