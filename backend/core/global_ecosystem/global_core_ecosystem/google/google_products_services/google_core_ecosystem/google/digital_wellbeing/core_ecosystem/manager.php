<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDigitalWellbeingCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("digital_wellbeing");
    }
}

function google_digital_wellbeing_core_manager(): GoogleCoreGoogleDigitalWellbeingCoreEcosystemManager
{
    return new GoogleCoreGoogleDigitalWellbeingCoreEcosystemManager();
}
