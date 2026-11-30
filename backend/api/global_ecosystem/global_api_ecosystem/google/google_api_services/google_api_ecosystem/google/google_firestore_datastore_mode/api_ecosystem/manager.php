<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleFirestoreDatastoreModeCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_firestore_datastore_mode");
    }
}

function google_google_firestore_datastore_mode_api_manager(): GoogleApiGoogleFirestoreDatastoreModeCoreEcosystemManager
{
    return new GoogleApiGoogleFirestoreDatastoreModeCoreEcosystemManager();
}
