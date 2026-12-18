<?php
/** EMBED Cohere API family metadata manager; no network calls. */
final class CohereFamilyManager {
    public static function getCatalog(): array {
        return ['provider_id'=>'cohere','api_family'=>'EMBED',
            'endpoint'=>'/v2/embed',
            'official_reference'=>'https://docs.cohere.com/reference/embed','status'=>'DOCUMENTED_CATALOG_ONLY',
            'live_connection_verified'=>false];
    }
}
