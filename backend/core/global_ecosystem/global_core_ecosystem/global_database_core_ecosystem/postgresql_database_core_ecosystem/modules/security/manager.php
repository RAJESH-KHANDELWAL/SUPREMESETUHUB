<?php
declare(strict_types=1);
/** Read-only CORE security metadata manager for postgresql; no network calls. */
function postgresql_core_security_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
