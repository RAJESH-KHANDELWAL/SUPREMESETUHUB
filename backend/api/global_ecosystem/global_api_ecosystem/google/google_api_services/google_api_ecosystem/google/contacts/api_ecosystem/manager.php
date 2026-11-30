<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiContactsManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("contacts");
    }
}

function google_contacts_api_manager(): GoogleApiContactsManager
{
    return new GoogleApiContactsManager();
}
