<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleFormsManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_forms");
    }
}

function google_google_forms_api_manager(): GoogleApiGoogleFormsManager
{
    return new GoogleApiGoogleFormsManager();
}
