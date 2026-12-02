<?php
declare(strict_types=1);
/** Read-only CORE capabilities metadata manager for proton; no network calls. */
function proton_core_capabilities_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
