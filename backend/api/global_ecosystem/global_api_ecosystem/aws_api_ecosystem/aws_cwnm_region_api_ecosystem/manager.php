<?php
/** Metadata-only API registry entry for CloudWatch Network Synthetic Monitor; no live API adapter is implied. */
final class AwsApiServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"CloudWatch Network Synthetic Monitor",'slug'=>"cwnm_region",'official_api_verified'=>false,'api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false,'status'=>'OFFICIAL_API_REFERENCE_NOT_YET_RECONCILED']; }
}
