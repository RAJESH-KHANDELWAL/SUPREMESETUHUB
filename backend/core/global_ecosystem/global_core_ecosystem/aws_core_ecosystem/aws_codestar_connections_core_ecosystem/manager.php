<?php
/** Metadata-only Core registry entry for AWS CodeStar Connections. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"AWS CodeStar Connections",'slug'=>"codestar_connections",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
