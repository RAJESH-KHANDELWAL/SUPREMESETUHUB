<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreLookerManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("looker");
    }
}

function google_looker_core_manager(): GoogleCoreLookerManager
{
    return new GoogleCoreLookerManager();
}
