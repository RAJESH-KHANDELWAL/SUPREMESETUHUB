<?php
/** Metadata-only Core registry entry for Amazon EC2 Auto Scaling. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Amazon EC2 Auto Scaling",'slug'=>"as",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
