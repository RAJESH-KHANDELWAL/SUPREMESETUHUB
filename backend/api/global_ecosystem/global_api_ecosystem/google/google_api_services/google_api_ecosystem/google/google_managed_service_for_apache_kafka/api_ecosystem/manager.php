<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleManagedServiceForApacheKafkaCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_managed_service_for_apache_kafka");
    }
}

function google_google_managed_service_for_apache_kafka_api_manager(): GoogleApiGoogleManagedServiceForApacheKafkaCoreEcosystemManager
{
    return new GoogleApiGoogleManagedServiceForApacheKafkaCoreEcosystemManager();
}
