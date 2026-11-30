<?php
/** Metadata-only Core registry entry for CloudWatch Logs. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"CloudWatch Logs",'slug'=>"cwl_region",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
