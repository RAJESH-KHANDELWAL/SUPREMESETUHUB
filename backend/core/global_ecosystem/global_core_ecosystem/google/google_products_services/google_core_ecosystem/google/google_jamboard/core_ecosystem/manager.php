<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleJamboardManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_jamboard");
    }
}

function google_google_jamboard_core_manager(): GoogleCoreGoogleJamboardManager
{
    return new GoogleCoreGoogleJamboardManager();
}
