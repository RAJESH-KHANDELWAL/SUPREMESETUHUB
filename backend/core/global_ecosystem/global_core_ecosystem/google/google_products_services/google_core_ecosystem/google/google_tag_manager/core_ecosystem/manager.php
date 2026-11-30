<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleTagManagerManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_tag_manager");
    }
}

function google_google_tag_manager_core_manager(): GoogleCoreGoogleTagManagerManager
{
    return new GoogleCoreGoogleTagManagerManager();
}
