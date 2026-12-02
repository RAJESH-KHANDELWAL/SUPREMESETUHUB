<?php
/** Read-only metadata facade for IBM Cloud Developer Developer CORE. */
function ibm_developer_core_metadata(): array { return json_decode(file_get_contents(__DIR__ . '/provider_metadata.json'), true, 512, JSON_THROW_ON_ERROR); }
