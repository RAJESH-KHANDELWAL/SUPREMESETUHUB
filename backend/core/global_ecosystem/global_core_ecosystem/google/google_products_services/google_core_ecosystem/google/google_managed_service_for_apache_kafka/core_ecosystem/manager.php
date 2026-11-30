<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleManagedServiceForApacheKafkaCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_managed_service_for_apache_kafka");
    }
}

function google_google_managed_service_for_apache_kafka_core_manager(): GoogleCoreGoogleManagedServiceForApacheKafkaCoreEcosystemManager
{
    return new GoogleCoreGoogleManagedServiceForApacheKafkaCoreEcosystemManager();
}
