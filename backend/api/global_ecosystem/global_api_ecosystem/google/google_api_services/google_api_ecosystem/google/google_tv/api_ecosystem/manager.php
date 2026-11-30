<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleTvCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_tv");
    }
}

function google_google_tv_api_manager(): GoogleApiGoogleTvCoreEcosystemManager
{
    return new GoogleApiGoogleTvCoreEcosystemManager();
}
