<?php
/** Metadata-only API registry entry for EC2 Instance Connect; no live API adapter is implied. */
final class AwsApiServiceManager {
    public function status(): array { return ['provider'=>'aws','name'=>"EC2 Instance Connect",'slug'=>"ec2_instance_connect",'official_api_verified'=>false,'api_available'=>null,'live_connection_verified'=>false,'network_requests_enabled'=>false,'status'=>'OFFICIAL_API_REFERENCE_NOT_YET_RECONCILED']; }
}
