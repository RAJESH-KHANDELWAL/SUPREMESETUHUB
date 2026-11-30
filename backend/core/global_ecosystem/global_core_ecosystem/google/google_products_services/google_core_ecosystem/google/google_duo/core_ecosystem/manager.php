<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDuoManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_duo");
    }
}

function google_google_duo_core_manager(): GoogleCoreGoogleDuoManager
{
    return new GoogleCoreGoogleDuoManager();
}
