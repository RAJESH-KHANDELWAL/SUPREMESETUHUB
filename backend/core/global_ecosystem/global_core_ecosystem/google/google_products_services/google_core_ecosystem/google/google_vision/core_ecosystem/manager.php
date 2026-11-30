<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleVisionManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_vision");
    }
}

function google_google_vision_core_manager(): GoogleCoreGoogleVisionManager
{
    return new GoogleCoreGoogleVisionManager();
}
