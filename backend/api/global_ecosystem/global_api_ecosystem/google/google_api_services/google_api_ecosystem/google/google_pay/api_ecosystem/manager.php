<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePayManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_pay");
    }
}

function google_google_pay_api_manager(): GoogleApiGooglePayManager
{
    return new GoogleApiGooglePayManager();
}
