<?php
declare(strict_types=1);
/** Read-only API providers metadata manager for mailchimp; no network calls. */
function mailchimp_api_providers_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
