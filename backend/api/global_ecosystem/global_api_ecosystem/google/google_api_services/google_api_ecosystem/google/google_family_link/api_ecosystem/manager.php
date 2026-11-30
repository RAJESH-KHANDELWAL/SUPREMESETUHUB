<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleFamilyLinkManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_family_link");
    }
}

function google_google_family_link_api_manager(): GoogleApiGoogleFamilyLinkManager
{
    return new GoogleApiGoogleFamilyLinkManager();
}
