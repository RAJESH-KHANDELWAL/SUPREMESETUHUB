<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleTranslateManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_translate");
    }
}

function google_google_translate_core_manager(): GoogleCoreGoogleTranslateManager
{
    return new GoogleCoreGoogleTranslateManager();
}
