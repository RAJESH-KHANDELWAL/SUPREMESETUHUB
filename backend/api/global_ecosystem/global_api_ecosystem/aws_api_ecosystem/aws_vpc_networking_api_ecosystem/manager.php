<?php
declare(strict_types=1);
/** AWS VPC Networking API family metadata facade; no HTTP requests. */
final class AwsVpcNetworkingApiManager { public static function status(): array { return ['success'=>true,'provider'=>'aws','family_id'=>'vpc_networking','package'=>'aws_vpc_networking_api_ecosystem','status'=>'API_CATALOG_ONLY','connected'=>false,'live_connection_verified'=>false,'network_requests_enabled'=>false]; } }
