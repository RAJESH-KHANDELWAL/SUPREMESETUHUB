<?php
declare(strict_types=1);
/** Read-only CORE docs metadata manager for five9; no network calls. */
function five9_core_docs_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
