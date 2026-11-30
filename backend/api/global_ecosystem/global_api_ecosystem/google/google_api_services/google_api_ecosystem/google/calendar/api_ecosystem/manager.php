<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiCalendarManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("calendar");
    }
}

function google_calendar_api_manager(): GoogleApiCalendarManager
{
    return new GoogleApiCalendarManager();
}
