<?php
declare(strict_types=1);
/** Read-only CORE docs metadata manager for dragonfly; no network calls. */
function dragonfly_core_docs_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
