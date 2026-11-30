<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCastCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cast");
    }
}

function google_google_cast_api_manager(): GoogleApiGoogleCastCoreEcosystemManager
{
    return new GoogleApiGoogleCastCoreEcosystemManager();
}
