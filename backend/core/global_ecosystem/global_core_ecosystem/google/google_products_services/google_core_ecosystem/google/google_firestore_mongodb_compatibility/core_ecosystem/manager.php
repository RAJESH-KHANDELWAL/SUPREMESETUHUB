<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleFirestoreMongodbCompatibilityCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_firestore_mongodb_compatibility");
    }
}

function google_google_firestore_mongodb_compatibility_core_manager(): GoogleCoreGoogleFirestoreMongodbCompatibilityCoreEcosystemManager
{
    return new GoogleCoreGoogleFirestoreMongodbCompatibilityCoreEcosystemManager();
}
