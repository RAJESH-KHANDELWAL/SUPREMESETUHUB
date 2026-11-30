<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleScholarCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_scholar");
    }
}

function google_google_scholar_api_manager(): GoogleApiGoogleScholarCoreEcosystemManager
{
    return new GoogleApiGoogleScholarCoreEcosystemManager();
}
