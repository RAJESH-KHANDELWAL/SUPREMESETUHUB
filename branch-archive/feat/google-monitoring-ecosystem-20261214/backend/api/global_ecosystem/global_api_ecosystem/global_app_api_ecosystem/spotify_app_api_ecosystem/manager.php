<?php
/** Read-only Spotify APP API discovery facade; not a live adapter. */
final class SpotifyAppApiManager { public const PROVIDER_ID='spotify'; public const PROVIDER_NAME='Spotify'; public const MODULES=["providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"]; public static function metadata(): array { return ['provider_id'=>self::PROVIDER_ID,'provider_name'=>self::PROVIDER_NAME,'layer'=>'API','status'=>'NOT_CONFIGURED','live_connection_verified'=>false,'modules'=>self::MODULES]; } }
