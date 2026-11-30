<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreContactsManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("contacts");
    }
}

function google_contacts_core_manager(): GoogleCoreContactsManager
{
    return new GoogleCoreContactsManager();
}
