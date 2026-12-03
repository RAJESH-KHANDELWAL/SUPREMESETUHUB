<?php
declare(strict_types=1);
/** Read-only CORE lifecycle metadata manager for vodafone_idea; no network calls. */
function vodafone_idea_core_lifecycle_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
