<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleTelecomSubscriberInsightsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_telecom_subscriber_insights");
    }
}

function google_google_telecom_subscriber_insights_api_manager(): GoogleApiGoogleTelecomSubscriberInsightsCoreEcosystemManager
{
    return new GoogleApiGoogleTelecomSubscriberInsightsCoreEcosystemManager();
}
