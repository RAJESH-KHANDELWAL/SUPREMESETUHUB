<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleTensorflowEnterpriseCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_tensorflow_enterprise");
    }
}

function google_google_tensorflow_enterprise_core_manager(): GoogleCoreGoogleTensorflowEnterpriseCoreEcosystemManager
{
    return new GoogleCoreGoogleTensorflowEnterpriseCoreEcosystemManager();
}
