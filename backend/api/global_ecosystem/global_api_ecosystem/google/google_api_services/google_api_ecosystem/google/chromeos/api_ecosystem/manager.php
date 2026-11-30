<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleChromeosCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("chromeos");
    }
}

function google_chromeos_api_manager(): GoogleApiGoogleChromeosCoreEcosystemManager
{
    return new GoogleApiGoogleChromeosCoreEcosystemManager();
}
