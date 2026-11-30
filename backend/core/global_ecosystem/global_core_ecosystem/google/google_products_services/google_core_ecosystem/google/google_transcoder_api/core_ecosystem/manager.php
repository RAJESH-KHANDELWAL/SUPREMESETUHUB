<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleTranscoderApiCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_transcoder_api");
    }
}

function google_google_transcoder_api_core_manager(): GoogleCoreGoogleTranscoderApiCoreEcosystemManager
{
    return new GoogleCoreGoogleTranscoderApiCoreEcosystemManager();
}
