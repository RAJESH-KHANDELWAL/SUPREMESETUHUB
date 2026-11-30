<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleWalletManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_wallet");
    }
}

function google_google_wallet_core_manager(): GoogleCoreGoogleWalletManager
{
    return new GoogleCoreGoogleWalletManager();
}
