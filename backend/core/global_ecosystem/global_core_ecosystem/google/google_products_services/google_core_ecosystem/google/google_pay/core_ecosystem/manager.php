<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePayManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_pay");
    }
}

function google_google_pay_core_manager(): GoogleCoreGooglePayManager
{
    return new GoogleCoreGooglePayManager();
}
