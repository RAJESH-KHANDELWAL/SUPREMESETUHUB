<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleManagedMicrosoftAdCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_managed_microsoft_ad");
    }
}

function google_google_managed_microsoft_ad_api_manager(): GoogleApiGoogleManagedMicrosoftAdCoreEcosystemManager
{
    return new GoogleApiGoogleManagedMicrosoftAdCoreEcosystemManager();
}
