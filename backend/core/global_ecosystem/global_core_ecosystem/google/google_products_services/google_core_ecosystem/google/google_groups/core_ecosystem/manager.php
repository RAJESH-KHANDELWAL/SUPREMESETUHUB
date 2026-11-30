<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleGroupsManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_groups");
    }
}

function google_google_groups_core_manager(): GoogleCoreGoogleGroupsManager
{
    return new GoogleCoreGoogleGroupsManager();
}
