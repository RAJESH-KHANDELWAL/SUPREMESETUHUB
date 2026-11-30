<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleFormsManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_forms");
    }
}

function google_google_forms_core_manager(): GoogleCoreGoogleFormsManager
{
    return new GoogleCoreGoogleFormsManager();
}
