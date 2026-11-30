<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiMeetManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("meet");
    }
}

function google_meet_api_manager(): GoogleApiMeetManager
{
    return new GoogleApiMeetManager();
}
