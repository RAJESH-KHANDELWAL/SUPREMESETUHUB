<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiDriveManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("drive");
    }
}

function google_drive_api_manager(): GoogleApiDriveManager
{
    return new GoogleApiDriveManager();
}
