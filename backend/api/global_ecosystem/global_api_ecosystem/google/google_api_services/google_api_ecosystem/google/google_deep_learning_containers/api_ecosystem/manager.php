<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDeepLearningContainersCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_deep_learning_containers");
    }
}

function google_google_deep_learning_containers_api_manager(): GoogleApiGoogleDeepLearningContainersCoreEcosystemManager
{
    return new GoogleApiGoogleDeepLearningContainersCoreEcosystemManager();
}
