<?php
declare(strict_types=1);
/** Metadata-only AWS API family facade. No credentials, signing or HTTP calls. */
final class AwsEc2ComputeApiManager {
    public static function status(): array {
        return ['success'=>true,'provider'=>'aws','family_id'=>'ec2_compute','package'=>'aws_ec2_compute_api_ecosystem',
            'status'=>'API_CATALOG_ONLY','connected'=>false,'live_connection_verified'=>false,
            'network_requests_enabled'=>false];
    }
}
