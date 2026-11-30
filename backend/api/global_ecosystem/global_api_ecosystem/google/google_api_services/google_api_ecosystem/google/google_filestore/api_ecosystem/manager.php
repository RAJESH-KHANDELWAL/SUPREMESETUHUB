<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleFilestoreCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_filestore");
    }
}

function google_google_filestore_api_manager(): GoogleApiGoogleFilestoreCoreEcosystemManager
{
    return new GoogleApiGoogleFilestoreCoreEcosystemManager();
}
