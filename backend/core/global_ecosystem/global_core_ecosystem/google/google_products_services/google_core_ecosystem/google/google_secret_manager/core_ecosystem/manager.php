<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSecretManagerManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_secret_manager");
    }
}

function google_google_secret_manager_core_manager(): GoogleCoreGoogleSecretManagerManager
{
    return new GoogleCoreGoogleSecretManagerManager();
}
