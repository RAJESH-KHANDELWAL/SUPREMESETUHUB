<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiAnalyticsManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("analytics");
    }
}

function google_analytics_api_manager(): GoogleApiAnalyticsManager
{
    return new GoogleApiAnalyticsManager();
}
