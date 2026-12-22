<?php
declare(strict_types=1);
/** Read-only CORE models metadata manager for tidb; no network calls. */
function tidb_core_models_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
