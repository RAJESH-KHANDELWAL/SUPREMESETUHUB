<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleKeepManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_keep");
    }
}

function google_google_keep_core_manager(): GoogleCoreGoogleKeepManager
{
    return new GoogleCoreGoogleKeepManager();
}
