<?php
/** Metadata-only Core registry entry for AWS IoT Greengrass V2. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"AWS IoT Greengrass V2",'slug'=>"greengrassv2",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
