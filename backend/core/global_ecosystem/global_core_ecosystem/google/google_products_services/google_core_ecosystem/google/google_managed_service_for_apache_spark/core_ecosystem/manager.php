<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleManagedServiceForApacheSparkCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_managed_service_for_apache_spark");
    }
}

function google_google_managed_service_for_apache_spark_core_manager(): GoogleCoreGoogleManagedServiceForApacheSparkCoreEcosystemManager
{
    return new GoogleCoreGoogleManagedServiceForApacheSparkCoreEcosystemManager();
}
