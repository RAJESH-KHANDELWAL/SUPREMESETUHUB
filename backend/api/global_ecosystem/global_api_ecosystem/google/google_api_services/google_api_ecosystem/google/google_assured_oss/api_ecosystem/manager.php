<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAssuredOssCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_assured_oss");
    }
}

function google_google_assured_oss_api_manager(): GoogleApiGoogleAssuredOssCoreEcosystemManager
{
    return new GoogleApiGoogleAssuredOssCoreEcosystemManager();
}
