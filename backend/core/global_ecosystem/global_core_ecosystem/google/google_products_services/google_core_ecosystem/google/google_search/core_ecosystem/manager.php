<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSearchManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_search");
    }
}

function google_google_search_core_manager(): GoogleCoreGoogleSearchManager
{
    return new GoogleCoreGoogleSearchManager();
}
