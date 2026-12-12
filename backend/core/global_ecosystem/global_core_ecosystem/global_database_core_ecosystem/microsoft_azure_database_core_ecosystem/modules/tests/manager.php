<?php
declare(strict_types=1);
/** Read-only CORE tests metadata manager for microsoft_azure; no network calls. */
function microsoft_azure_core_tests_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
