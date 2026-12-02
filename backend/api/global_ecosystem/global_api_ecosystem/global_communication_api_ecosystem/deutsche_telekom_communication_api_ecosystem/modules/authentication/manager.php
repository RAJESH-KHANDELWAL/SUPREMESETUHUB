<?php
declare(strict_types=1);
/** Read-only API authentication metadata manager for deutsche_telekom; no network calls. */
function deutsche_telekom_api_authentication_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
