<?php
/** Metadata-only Core registry entry for AWS Sign-In. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"AWS Sign-In",'slug'=>"signin_service",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
