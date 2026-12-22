<?php
declare(strict_types=1);
/** Read-only CORE models metadata manager for cockroachdb; no network calls. */
function cockroachdb_core_models_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
