<?php
declare(strict_types=1);
/** Read-only CORE taxonomy metadata manager for discord; no network calls. */
function discord_core_taxonomy_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
