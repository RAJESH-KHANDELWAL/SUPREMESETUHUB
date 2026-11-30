<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleMessagesCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_messages");
    }
}

function google_google_messages_api_manager(): GoogleApiGoogleMessagesCoreEcosystemManager
{
    return new GoogleApiGoogleMessagesCoreEcosystemManager();
}
