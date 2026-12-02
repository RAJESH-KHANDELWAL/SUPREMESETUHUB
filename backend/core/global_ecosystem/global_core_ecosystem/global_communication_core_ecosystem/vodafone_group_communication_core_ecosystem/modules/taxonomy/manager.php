<?php
declare(strict_types=1);
/** Read-only CORE taxonomy metadata manager for vodafone_group; no network calls. */
function vodafone_group_core_taxonomy_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
