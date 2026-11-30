<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCorePhotosManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("photos");
    }
}

function google_photos_core_manager(): GoogleCorePhotosManager
{
    return new GoogleCorePhotosManager();
}
