<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleFirestoreMongodbCompatibilityCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_firestore_mongodb_compatibility");
    }
}

function google_google_firestore_mongodb_compatibility_api_manager(): GoogleApiGoogleFirestoreMongodbCompatibilityCoreEcosystemManager
{
    return new GoogleApiGoogleFirestoreMongodbCompatibilityCoreEcosystemManager();
}
