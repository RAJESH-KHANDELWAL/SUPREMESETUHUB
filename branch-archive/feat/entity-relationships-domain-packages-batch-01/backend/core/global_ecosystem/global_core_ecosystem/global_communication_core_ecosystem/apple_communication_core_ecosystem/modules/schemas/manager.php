<?php
declare(strict_types=1);
/** Read-only CORE schemas metadata manager for apple; no network calls. */
function apple_core_schemas_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
