<?php
/** Metadata-only Core registry entry for Amazon Polly. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Amazon Polly",'slug'=>"pol",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
