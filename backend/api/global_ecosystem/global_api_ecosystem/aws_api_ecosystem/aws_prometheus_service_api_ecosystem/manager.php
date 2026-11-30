<?php
/** Metadata-only API registry entry for Amazon Managed Service for Prometheus; no live API adapter is implied. */
final class AwsApiServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"Amazon Managed Service for Prometheus",'slug'=>"prometheus_service",'official_api_verified'=>false,'api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false,'status'=>'OFFICIAL_API_REFERENCE_NOT_YET_RECONCILED']; }
}
