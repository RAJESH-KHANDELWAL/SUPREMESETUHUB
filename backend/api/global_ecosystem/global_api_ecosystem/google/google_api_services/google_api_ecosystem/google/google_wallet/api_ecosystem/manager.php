<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleWalletManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_wallet");
    }
}

function google_google_wallet_api_manager(): GoogleApiGoogleWalletManager
{
    return new GoogleApiGoogleWalletManager();
}
