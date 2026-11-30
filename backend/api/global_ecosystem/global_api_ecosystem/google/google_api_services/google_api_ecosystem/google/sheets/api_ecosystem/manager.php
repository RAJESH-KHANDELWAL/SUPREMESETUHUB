<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiSheetsManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("sheets");
    }
}

function google_sheets_api_manager(): GoogleApiSheetsManager
{
    return new GoogleApiSheetsManager();
}
