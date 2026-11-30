<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiLookerManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("looker");
    }
}

function google_looker_api_manager(): GoogleApiLookerManager
{
    return new GoogleApiLookerManager();
}
