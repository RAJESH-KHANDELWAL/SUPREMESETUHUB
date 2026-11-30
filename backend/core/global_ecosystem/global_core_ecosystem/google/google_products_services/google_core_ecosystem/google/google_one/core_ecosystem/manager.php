<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleOneManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_one");
    }
}

function google_google_one_core_manager(): GoogleCoreGoogleOneManager
{
    return new GoogleCoreGoogleOneManager();
}
