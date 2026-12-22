<?php
declare(strict_types=1);
/** AWS lightsail API family metadata facade; no HTTP requests. */
final class AwsLightsailApiManager { public static function status(): array { return ['success'=>true,'provider'=>'aws','family_id'=>'lightsail','package'=>'aws_lightsail_api_ecosystem','status'=>'API_CATALOG_ONLY','connected'=>false,'live_connection_verified'=>false,'network_requests_enabled'=>false]; } }
