<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiPhotosManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("photos");
    }
}

function google_photos_api_manager(): GoogleApiPhotosManager
{
    return new GoogleApiPhotosManager();
}
