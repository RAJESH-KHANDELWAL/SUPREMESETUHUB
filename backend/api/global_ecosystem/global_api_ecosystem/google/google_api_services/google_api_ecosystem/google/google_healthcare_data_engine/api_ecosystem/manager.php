<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleHealthcareDataEngineCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_healthcare_data_engine");
    }
}

function google_google_healthcare_data_engine_api_manager(): GoogleApiGoogleHealthcareDataEngineCoreEcosystemManager
{
    return new GoogleApiGoogleHealthcareDataEngineCoreEcosystemManager();
}
