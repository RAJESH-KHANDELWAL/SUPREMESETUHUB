<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleFontsManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_fonts");
    }
}

function google_google_fonts_api_manager(): GoogleApiGoogleFontsManager
{
    return new GoogleApiGoogleFontsManager();
}
