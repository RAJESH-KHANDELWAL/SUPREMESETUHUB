<?php
declare(strict_types=1);
/** Read-only CORE models metadata manager for apache_doris; no network calls. */
function apache_doris_core_models_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
