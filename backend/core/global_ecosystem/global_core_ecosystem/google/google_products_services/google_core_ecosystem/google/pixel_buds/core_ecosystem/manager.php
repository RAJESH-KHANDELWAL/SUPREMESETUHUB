<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePixelBudsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("pixel_buds");
    }
}

function google_pixel_buds_core_manager(): GoogleCoreGooglePixelBudsCoreEcosystemManager
{
    return new GoogleCoreGooglePixelBudsCoreEcosystemManager();
}
