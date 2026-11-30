<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleTensorflowCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("tensorflow");
    }
}

function google_tensorflow_core_manager(): GoogleCoreGoogleTensorflowCoreEcosystemManager
{
    return new GoogleCoreGoogleTensorflowCoreEcosystemManager();
}
