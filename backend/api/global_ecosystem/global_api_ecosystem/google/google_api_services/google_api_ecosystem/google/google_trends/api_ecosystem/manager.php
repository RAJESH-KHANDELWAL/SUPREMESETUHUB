<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleTrendsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_trends");
    }
}

function google_google_trends_api_manager(): GoogleApiGoogleTrendsCoreEcosystemManager
{
    return new GoogleApiGoogleTrendsCoreEcosystemManager();
}
