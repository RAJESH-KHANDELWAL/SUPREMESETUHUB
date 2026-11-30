<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePixelManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_pixel");
    }
}

function google_google_pixel_core_manager(): GoogleCoreGooglePixelManager
{
    return new GoogleCoreGooglePixelManager();
}
