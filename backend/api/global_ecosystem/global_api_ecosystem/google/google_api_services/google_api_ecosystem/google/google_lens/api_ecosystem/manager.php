<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleLensCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_lens");
    }
}

function google_google_lens_api_manager(): GoogleApiGoogleLensCoreEcosystemManager
{
    return new GoogleApiGoogleLensCoreEcosystemManager();
}
