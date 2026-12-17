<?php
declare(strict_types=1);
/** Read-only CORE authentication metadata manager for digitalocean; no network calls. */
function digitalocean_core_authentication_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
