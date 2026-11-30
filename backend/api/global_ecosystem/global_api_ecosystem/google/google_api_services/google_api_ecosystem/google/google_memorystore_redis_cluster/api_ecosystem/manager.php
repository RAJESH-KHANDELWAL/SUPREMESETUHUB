<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleMemorystoreRedisClusterCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_memorystore_redis_cluster");
    }
}

function google_google_memorystore_redis_cluster_api_manager(): GoogleApiGoogleMemorystoreRedisClusterCoreEcosystemManager
{
    return new GoogleApiGoogleMemorystoreRedisClusterCoreEcosystemManager();
}
