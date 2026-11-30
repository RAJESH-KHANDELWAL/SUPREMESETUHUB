<?php
/** Metadata-only Core registry entry for AWS IoT Device Defender. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"AWS IoT Device Defender",'slug'=>"iot_device_defender",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
