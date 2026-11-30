<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleMemorystoreRedisClusterCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_memorystore_redis_cluster");
    }
}

function google_google_memorystore_redis_cluster_core_manager(): GoogleCoreGoogleMemorystoreRedisClusterCoreEcosystemManager
{
    return new GoogleCoreGoogleMemorystoreRedisClusterCoreEcosystemManager();
}
