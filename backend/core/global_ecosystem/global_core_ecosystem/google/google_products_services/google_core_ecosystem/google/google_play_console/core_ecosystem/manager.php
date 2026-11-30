<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePlayConsoleManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_play_console");
    }
}

function google_google_play_console_core_manager(): GoogleCoreGooglePlayConsoleManager
{
    return new GoogleCoreGooglePlayConsoleManager();
}
