<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleNotebooklmCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("notebooklm");
    }
}

function google_notebooklm_api_manager(): GoogleApiGoogleNotebooklmCoreEcosystemManager
{
    return new GoogleApiGoogleNotebooklmCoreEcosystemManager();
}
