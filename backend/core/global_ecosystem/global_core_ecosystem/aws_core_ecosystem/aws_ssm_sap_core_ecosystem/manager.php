<?php
/** Metadata-only Core registry entry for AWS Systems Manager for SAP. */
final class AwsCoreServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"AWS Systems Manager for SAP",'slug'=>"ssm_sap",'inventory_class'=>'GENERAL_REFERENCE_ENTRY','api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false]; }
}
