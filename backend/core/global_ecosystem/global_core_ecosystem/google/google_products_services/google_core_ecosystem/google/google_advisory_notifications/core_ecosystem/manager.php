<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAdvisoryNotificationsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_advisory_notifications");
    }
}

function google_google_advisory_notifications_core_manager(): GoogleCoreGoogleAdvisoryNotificationsCoreEcosystemManager
{
    return new GoogleCoreGoogleAdvisoryNotificationsCoreEcosystemManager();
}
