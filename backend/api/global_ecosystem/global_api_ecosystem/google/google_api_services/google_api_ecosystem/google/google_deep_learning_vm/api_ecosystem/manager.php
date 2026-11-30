<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDeepLearningVmCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_deep_learning_vm");
    }
}

function google_google_deep_learning_vm_api_manager(): GoogleApiGoogleDeepLearningVmCoreEcosystemManager
{
    return new GoogleApiGoogleDeepLearningVmCoreEcosystemManager();
}
