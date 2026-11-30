<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleIdentityManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_identity");
    }
}

function google_google_identity_core_manager(): GoogleCoreGoogleIdentityManager
{
    return new GoogleCoreGoogleIdentityManager();
}
