<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDocumentAiManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_document_ai");
    }
}

function google_google_document_ai_core_manager(): GoogleCoreGoogleDocumentAiManager
{
    return new GoogleCoreGoogleDocumentAiManager();
}
