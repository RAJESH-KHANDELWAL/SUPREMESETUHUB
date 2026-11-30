<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreLookStudioManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("look_studio");
    }
}

function google_look_studio_core_manager(): GoogleCoreLookStudioManager
{
    return new GoogleCoreLookStudioManager();
}
