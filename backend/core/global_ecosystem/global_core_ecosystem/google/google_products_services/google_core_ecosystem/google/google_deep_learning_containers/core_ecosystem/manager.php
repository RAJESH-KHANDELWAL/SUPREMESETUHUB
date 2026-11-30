<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDeepLearningContainersCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_deep_learning_containers");
    }
}

function google_google_deep_learning_containers_core_manager(): GoogleCoreGoogleDeepLearningContainersCoreEcosystemManager
{
    return new GoogleCoreGoogleDeepLearningContainersCoreEcosystemManager();
}
