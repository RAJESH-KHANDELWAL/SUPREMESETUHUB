<?php
/** Metadata-only Core registry entry for Lambda. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Lambda",'slug'=>"lambda_service",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
