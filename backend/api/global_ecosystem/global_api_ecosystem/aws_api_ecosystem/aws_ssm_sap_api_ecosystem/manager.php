<?php
/** Metadata-only API registry entry for AWS Systems Manager for SAP; no live API adapter is implied. */
final class AwsApiServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"AWS Systems Manager for SAP",'slug'=>"ssm_sap",'official_api_verified'=>false,'api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false,'status'=>'OFFICIAL_API_REFERENCE_NOT_YET_RECONCILED']; }
}
