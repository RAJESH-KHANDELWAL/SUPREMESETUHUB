<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleNestManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_nest");
    }
}

function google_google_nest_core_manager(): GoogleCoreGoogleNestManager
{
    return new GoogleCoreGoogleNestManager();
}
