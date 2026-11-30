<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleFamilyLinkManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_family_link");
    }
}

function google_google_family_link_core_manager(): GoogleCoreGoogleFamilyLinkManager
{
    return new GoogleCoreGoogleFamilyLinkManager();
}
