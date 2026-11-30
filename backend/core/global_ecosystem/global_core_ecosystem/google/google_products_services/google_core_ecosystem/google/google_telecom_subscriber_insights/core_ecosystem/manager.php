<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleTelecomSubscriberInsightsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_telecom_subscriber_insights");
    }
}

function google_google_telecom_subscriber_insights_core_manager(): GoogleCoreGoogleTelecomSubscriberInsightsCoreEcosystemManager
{
    return new GoogleCoreGoogleTelecomSubscriberInsightsCoreEcosystemManager();
}
