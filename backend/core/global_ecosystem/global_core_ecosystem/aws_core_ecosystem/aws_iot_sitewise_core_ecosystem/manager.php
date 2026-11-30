<?php
/** Metadata-only Core registry entry for AWS IoT SiteWise. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"AWS IoT SiteWise",'slug'=>"iot_sitewise",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
