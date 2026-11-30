<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreMeetManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("meet");
    }
}

function google_meet_core_manager(): GoogleCoreMeetManager
{
    return new GoogleCoreMeetManager();
}
