<?php
declare(strict_types=1);
/** Read-only API webhooks metadata manager for 8x8; no network calls. */
function api_8x8_webhooks_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
