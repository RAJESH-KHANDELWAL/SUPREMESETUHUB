<?php
declare(strict_types=1);
/** Metadata-only AWS API family facade. No credentials, signing or HTTP calls. */
final class AwsIamStsApiManager {
    public static function status(): array {
        return ['success'=>true,'provider'=>'aws','family_id'=>'iam_sts','package'=>'aws_iam_sts_api_ecosystem',
            'status'=>'API_CATALOG_ONLY','connected'=>false,'live_connection_verified'=>false,
            'network_requests_enabled'=>false];
    }
}
