<?php
/** Metadata-only Core registry entry for AWS Auto Scaling. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"AWS Auto Scaling",'slug'=>"autoscaling_region",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
