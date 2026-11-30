<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleFilesByGoogleCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("files_by_google");
    }
}

function google_files_by_google_api_manager(): GoogleApiGoogleFilesByGoogleCoreEcosystemManager
{
    return new GoogleApiGoogleFilesByGoogleCoreEcosystemManager();
}
