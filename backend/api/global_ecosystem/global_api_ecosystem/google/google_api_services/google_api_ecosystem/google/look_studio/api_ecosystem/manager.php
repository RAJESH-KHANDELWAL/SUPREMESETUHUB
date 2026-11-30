<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiLookStudioManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("look_studio");
    }
}

function google_look_studio_api_manager(): GoogleApiLookStudioManager
{
    return new GoogleApiLookStudioManager();
}
