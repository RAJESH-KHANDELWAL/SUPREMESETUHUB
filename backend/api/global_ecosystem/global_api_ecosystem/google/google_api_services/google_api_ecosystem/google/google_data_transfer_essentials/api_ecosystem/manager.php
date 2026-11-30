<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDataTransferEssentialsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_data_transfer_essentials");
    }
}

function google_google_data_transfer_essentials_api_manager(): GoogleApiGoogleDataTransferEssentialsCoreEcosystemManager
{
    return new GoogleApiGoogleDataTransferEssentialsCoreEcosystemManager();
}
