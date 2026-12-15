<?php
declare(strict_types=1);
/** Read-only API schemas metadata manager for pinecone; no network calls. */
function pinecone_api_schemas_metadata(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/module.json'), true, 512, JSON_THROW_ON_ERROR);
}
