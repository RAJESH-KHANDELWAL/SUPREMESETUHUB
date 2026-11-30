<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleWearOsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("wear_os");
    }
}

function google_wear_os_api_manager(): GoogleApiGoogleWearOsCoreEcosystemManager
{
    return new GoogleApiGoogleWearOsCoreEcosystemManager();
}
