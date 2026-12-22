<?php
declare(strict_types=1);
/** Read-only API rate_limits metadata manager for mailgun; no network calls. */
function mailgun_api_rate_limits_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
