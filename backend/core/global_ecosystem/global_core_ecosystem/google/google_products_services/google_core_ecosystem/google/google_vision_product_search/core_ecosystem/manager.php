<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleVisionProductSearchCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_vision_product_search");
    }
}

function google_google_vision_product_search_core_manager(): GoogleCoreGoogleVisionProductSearchCoreEcosystemManager
{
    return new GoogleCoreGoogleVisionProductSearchCoreEcosystemManager();
}
