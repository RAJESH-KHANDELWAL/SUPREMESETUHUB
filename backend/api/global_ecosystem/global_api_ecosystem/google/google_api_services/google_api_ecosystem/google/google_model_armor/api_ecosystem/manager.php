<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleModelArmorCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_model_armor");
    }
}

function google_google_model_armor_api_manager(): GoogleApiGoogleModelArmorCoreEcosystemManager
{
    return new GoogleApiGoogleModelArmorCoreEcosystemManager();
}
