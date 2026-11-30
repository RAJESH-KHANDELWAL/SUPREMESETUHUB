<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAppsheetManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_appsheet");
    }
}

function google_google_appsheet_core_manager(): GoogleCoreGoogleAppsheetManager
{
    return new GoogleCoreGoogleAppsheetManager();
}
