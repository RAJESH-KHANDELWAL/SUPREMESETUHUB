<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDataTransferEssentialsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_data_transfer_essentials");
    }
}

function google_google_data_transfer_essentials_core_manager(): GoogleCoreGoogleDataTransferEssentialsCoreEcosystemManager
{
    return new GoogleCoreGoogleDataTransferEssentialsCoreEcosystemManager();
}
