<?php
/** Metadata-only Core registry entry for Amazon SNS. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Amazon SNS",'slug'=>"sns",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
