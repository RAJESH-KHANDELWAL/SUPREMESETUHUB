<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDatastreamCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_datastream");
    }
}

function google_google_datastream_api_manager(): GoogleApiGoogleDatastreamCoreEcosystemManager
{
    return new GoogleApiGoogleDatastreamCoreEcosystemManager();
}
