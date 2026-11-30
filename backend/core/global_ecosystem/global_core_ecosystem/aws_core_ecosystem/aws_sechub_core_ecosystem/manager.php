<?php
/** Metadata-only Core registry entry for Security Hub CSPM. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Security Hub CSPM",'slug'=>"sechub",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
