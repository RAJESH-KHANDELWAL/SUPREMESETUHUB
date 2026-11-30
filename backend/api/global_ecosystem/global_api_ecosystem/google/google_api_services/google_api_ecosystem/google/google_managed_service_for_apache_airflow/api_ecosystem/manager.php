<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleManagedServiceForApacheAirflowCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_managed_service_for_apache_airflow");
    }
}

function google_google_managed_service_for_apache_airflow_api_manager(): GoogleApiGoogleManagedServiceForApacheAirflowCoreEcosystemManager
{
    return new GoogleApiGoogleManagedServiceForApacheAirflowCoreEcosystemManager();
}
