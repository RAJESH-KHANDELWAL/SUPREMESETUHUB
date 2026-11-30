<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleFirestoreDatastoreModeCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_firestore_datastore_mode");
    }
}

function google_google_firestore_datastore_mode_core_manager(): GoogleCoreGoogleFirestoreDatastoreModeCoreEcosystemManager
{
    return new GoogleCoreGoogleFirestoreDatastoreModeCoreEcosystemManager();
}
