<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleTranscoderApiCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_transcoder_api");
    }
}

function google_google_transcoder_api_api_manager(): GoogleApiGoogleTranscoderApiCoreEcosystemManager
{
    return new GoogleApiGoogleTranscoderApiCoreEcosystemManager();
}
