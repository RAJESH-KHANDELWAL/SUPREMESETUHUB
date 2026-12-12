<?php
declare(strict_types=1);
/** Read-only CORE security metadata manager for messagebird_legacy; no network calls. */
function messagebird_legacy_core_security_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
