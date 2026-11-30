<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleMessagesCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_messages");
    }
}

function google_google_messages_core_manager(): GoogleCoreGoogleMessagesCoreEcosystemManager
{
    return new GoogleCoreGoogleMessagesCoreEcosystemManager();
}
