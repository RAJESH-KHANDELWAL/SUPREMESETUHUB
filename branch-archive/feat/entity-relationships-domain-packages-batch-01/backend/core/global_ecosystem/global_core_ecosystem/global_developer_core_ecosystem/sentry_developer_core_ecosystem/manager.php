<?php
/** Read-only metadata facade for Sentry Developer CORE. */
function sentry_developer_core_metadata(): array { return json_decode(file_get_contents(__DIR__ . '/provider_metadata.json'), true, 512, JSON_THROW_ON_ERROR); }
