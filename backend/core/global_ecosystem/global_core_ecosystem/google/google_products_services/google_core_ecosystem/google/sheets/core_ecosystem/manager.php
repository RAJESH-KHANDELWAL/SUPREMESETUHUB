<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreSheetsManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("sheets");
    }
}

function google_sheets_core_manager(): GoogleCoreSheetsManager
{
    return new GoogleCoreSheetsManager();
}
