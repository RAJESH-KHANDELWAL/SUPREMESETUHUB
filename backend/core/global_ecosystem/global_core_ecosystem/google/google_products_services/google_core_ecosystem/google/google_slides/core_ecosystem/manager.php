<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSlidesManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_slides");
    }
}

function google_google_slides_core_manager(): GoogleCoreGoogleSlidesManager
{
    return new GoogleCoreGoogleSlidesManager();
}
