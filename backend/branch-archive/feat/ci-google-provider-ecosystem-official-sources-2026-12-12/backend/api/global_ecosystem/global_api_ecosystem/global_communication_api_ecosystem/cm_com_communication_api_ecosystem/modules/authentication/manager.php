<?php
declare(strict_types=1);
/** Read-only API authentication metadata manager for cm_com; no network calls. */
function cm_com_api_authentication_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
