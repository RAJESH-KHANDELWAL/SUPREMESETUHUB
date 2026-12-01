<?php
/** LEGACY_CLASSIFY Cohere API family metadata manager; no network calls. */
final class CohereFamilyManager {
    public static function getCatalog(): array {
        return ['provider_id'=>'cohere','api_family'=>'LEGACY_CLASSIFY',
            'endpoint'=>null,
            'official_reference'=>'https://docs.cohere.com/','status'=>'LEGACY_COMPATIBILITY',
            'live_connection_verified'=>false];
    }
}
