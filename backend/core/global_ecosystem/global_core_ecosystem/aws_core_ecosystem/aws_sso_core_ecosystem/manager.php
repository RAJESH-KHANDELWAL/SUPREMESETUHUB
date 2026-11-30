<?php
/** Metadata-only Core registry entry for IAM Identity Center. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"IAM Identity Center",'slug'=>"sso",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
