<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleStoreManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_store");
    }
}

function google_google_store_api_manager(): GoogleApiGoogleStoreManager
{
    return new GoogleApiGoogleStoreManager();
}
