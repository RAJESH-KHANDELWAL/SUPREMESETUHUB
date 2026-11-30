<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleStoreManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_store");
    }
}

function google_google_store_core_manager(): GoogleCoreGoogleStoreManager
{
    return new GoogleCoreGoogleStoreManager();
}
