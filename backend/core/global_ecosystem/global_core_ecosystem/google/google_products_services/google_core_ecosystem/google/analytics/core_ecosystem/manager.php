<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreAnalyticsManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("analytics");
    }
}

function google_analytics_core_manager(): GoogleCoreAnalyticsManager
{
    return new GoogleCoreAnalyticsManager();
}
