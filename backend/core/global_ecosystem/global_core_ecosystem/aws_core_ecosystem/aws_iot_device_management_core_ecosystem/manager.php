<?php
/** Metadata-only Core registry entry for AWS IoT Device Management. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"AWS IoT Device Management",'slug'=>"iot_device_management",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
