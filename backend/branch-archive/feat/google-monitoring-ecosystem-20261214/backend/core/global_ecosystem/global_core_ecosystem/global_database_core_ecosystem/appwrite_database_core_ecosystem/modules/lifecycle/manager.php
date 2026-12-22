<?php
declare(strict_types=1);
/** Read-only CORE lifecycle metadata manager for appwrite; no network calls. */
function appwrite_core_lifecycle_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
