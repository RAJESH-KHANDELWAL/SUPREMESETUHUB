<?php
/** RERANK Cohere API family metadata manager; no network calls. */
final class CohereFamilyManager {
    public static function getCatalog(): array {
        return ['provider_id'=>'cohere','api_family'=>'RERANK',
            'endpoint'=>'/v2/rerank',
            'official_reference'=>'https://docs.cohere.com/reference/rerank','status'=>'DOCUMENTED_CATALOG_ONLY',
            'live_connection_verified'=>false];
    }
}
