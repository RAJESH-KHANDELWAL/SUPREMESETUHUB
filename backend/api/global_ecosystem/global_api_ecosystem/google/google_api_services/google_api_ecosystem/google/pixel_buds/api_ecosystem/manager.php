<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePixelBudsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("pixel_buds");
    }
}

function google_pixel_buds_api_manager(): GoogleApiGooglePixelBudsCoreEcosystemManager
{
    return new GoogleApiGooglePixelBudsCoreEcosystemManager();
}
