<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreDocsManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("docs");
    }
}

function google_docs_core_manager(): GoogleCoreDocsManager
{
    return new GoogleCoreDocsManager();
}
