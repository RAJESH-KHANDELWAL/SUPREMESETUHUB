<?php
/** CHAT Cohere API family metadata manager; no network calls. */
final class CohereFamilyManager {
    public static function getCatalog(): array {
        return ['provider_id'=>'cohere','api_family'=>'CHAT',
            'endpoint'=>'/v2/chat',
            'official_reference'=>'https://docs.cohere.com/v2/reference/chat','status'=>'DOCUMENTED_CATALOG_ONLY',
            'live_connection_verified'=>false];
    }
}
