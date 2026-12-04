<?php
/** AUDIO_TRANSCRIPTIONS Cohere API family metadata manager; no network calls. */
final class CohereFamilyManager {
    public static function getCatalog(): array {
        return ['provider_id'=>'cohere','api_family'=>'AUDIO_TRANSCRIPTIONS',
            'endpoint'=>'/v2/audio/transcriptions',
            'official_reference'=>'https://docs.cohere.com/reference/create-audio-transcription','status'=>'DOCUMENTED_CATALOG_ONLY',
            'live_connection_verified'=>false];
    }
}
