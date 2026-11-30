<?php
/** Metadata-only Core registry entry for AWS IoT Greengrass V1. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"AWS IoT Greengrass V1",'slug'=>"greengrass",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
