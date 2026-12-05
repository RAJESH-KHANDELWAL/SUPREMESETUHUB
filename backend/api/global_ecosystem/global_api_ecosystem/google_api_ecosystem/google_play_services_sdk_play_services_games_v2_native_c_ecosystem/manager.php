<?php
/** Metadata-only manager for Google Play Games Services v2 Native C SDK for Android. */
function google_offering_metadata(): array {
    $path = __DIR__ . '/official_metadata.json';
    $data = json_decode((string) file_get_contents($path), true, 512, JSON_THROW_ON_ERROR);
    return $data;
}
function google_offering_status(): array {
    $metadata = google_offering_metadata();
    return ['connected' => false, 'execution_enabled' => false, 'mode' => 'metadata_only', 'entity_type' => $metadata['entity_type']];
}
