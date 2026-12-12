<?php
declare(strict_types=1);
/** Read-only CORE events metadata manager for vodafone_group; no network calls. */
function vodafone_group_core_events_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
