<?php
/** Metadata-only Core registry entry for App Runner. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"App Runner",'slug'=>"apprunner",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
