<?php
/** Read-only API metadata facade for Microsoft Developer. */
function microsoft_developer_api_metadata(): array { return json_decode(file_get_contents(__DIR__ . '/provider_metadata.json'), true, 512, JSON_THROW_ON_ERROR); }
