<?php
/** Metadata-only Core registry entry for Amazon EFS. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Amazon EFS",'slug'=>"elasticfilesystem",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
