<?php
declare(strict_types=1);
/** Read-only CORE authentication metadata manager for qdrant; no network calls. */
function qdrant_core_authentication_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
