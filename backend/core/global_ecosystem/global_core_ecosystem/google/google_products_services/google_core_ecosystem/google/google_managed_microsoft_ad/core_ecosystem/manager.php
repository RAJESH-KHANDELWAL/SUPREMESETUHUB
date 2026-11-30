<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleManagedMicrosoftAdCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_managed_microsoft_ad");
    }
}

function google_google_managed_microsoft_ad_core_manager(): GoogleCoreGoogleManagedMicrosoftAdCoreEcosystemManager
{
    return new GoogleCoreGoogleManagedMicrosoftAdCoreEcosystemManager();
}
