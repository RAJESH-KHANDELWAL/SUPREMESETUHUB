<?php
/** Metadata-only Core registry entry for CodeCommit. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"CodeCommit",'slug'=>"codecommit",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
