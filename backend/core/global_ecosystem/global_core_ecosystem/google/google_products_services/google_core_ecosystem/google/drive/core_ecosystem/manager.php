<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreDriveManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("drive");
    }
}

function google_drive_core_manager(): GoogleCoreDriveManager
{
    return new GoogleCoreDriveManager();
}
