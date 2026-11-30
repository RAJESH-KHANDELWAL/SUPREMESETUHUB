<?php
/** Metadata-only Core registry entry for AWS Service Catalog endpoints and quotas. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"AWS Service Catalog endpoints and quotas",'slug'=>"servicecatalog",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
