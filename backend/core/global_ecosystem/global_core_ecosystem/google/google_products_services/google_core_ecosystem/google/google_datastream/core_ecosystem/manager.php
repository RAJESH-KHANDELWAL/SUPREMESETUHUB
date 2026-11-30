<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDatastreamCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_datastream");
    }
}

function google_google_datastream_core_manager(): GoogleCoreGoogleDatastreamCoreEcosystemManager
{
    return new GoogleCoreGoogleDatastreamCoreEcosystemManager();
}
