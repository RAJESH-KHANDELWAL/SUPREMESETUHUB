<?php
/** Metadata-only Core registry entry for AWS IoT FleetWise. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"AWS IoT FleetWise",'slug'=>"iotfleetwise",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
