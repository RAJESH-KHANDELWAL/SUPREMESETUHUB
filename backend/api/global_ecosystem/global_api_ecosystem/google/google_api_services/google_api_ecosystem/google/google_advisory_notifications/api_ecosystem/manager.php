<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAdvisoryNotificationsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_advisory_notifications");
    }
}

function google_google_advisory_notifications_api_manager(): GoogleApiGoogleAdvisoryNotificationsCoreEcosystemManager
{
    return new GoogleApiGoogleAdvisoryNotificationsCoreEcosystemManager();
}
