<?php
declare(strict_types=1);
/** Metadata-only AWS API family facade. No credentials, signing or HTTP calls. */
final class AwsCloudtrailApiManager {
    public static function status(): array {
        return ['success'=>true,'provider'=>'aws','family_id'=>'cloudtrail','package'=>'aws_cloudtrail_api_ecosystem',
            'status'=>'API_CATALOG_ONLY','connected'=>false,'live_connection_verified'=>false,
            'network_requests_enabled'=>false];
    }
}
