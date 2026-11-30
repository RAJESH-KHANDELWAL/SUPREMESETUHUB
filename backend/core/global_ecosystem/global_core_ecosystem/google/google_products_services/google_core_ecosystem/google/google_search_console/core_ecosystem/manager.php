<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSearchConsoleManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_search_console");
    }
}

function google_google_search_console_core_manager(): GoogleCoreGoogleSearchConsoleManager
{
    return new GoogleCoreGoogleSearchConsoleManager();
}
