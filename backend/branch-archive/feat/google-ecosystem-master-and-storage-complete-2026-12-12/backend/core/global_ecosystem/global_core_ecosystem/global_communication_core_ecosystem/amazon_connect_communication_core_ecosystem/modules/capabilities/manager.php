<?php
declare(strict_types=1);
/** Read-only CORE capabilities metadata manager for amazon_connect; no network calls. */
function amazon_connect_core_capabilities_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
