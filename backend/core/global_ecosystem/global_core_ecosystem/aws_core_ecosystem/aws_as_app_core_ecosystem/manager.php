<?php
/** Metadata-only Core registry entry for Application Auto Scaling. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Application Auto Scaling",'slug'=>"as_app",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
