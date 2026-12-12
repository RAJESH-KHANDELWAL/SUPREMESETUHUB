<?php
/** Read-only Josh APP API discovery facade; not a live adapter. */
final class JoshAppApiManager { public const PROVIDER_ID='josh'; public const PROVIDER_NAME='Josh'; public const MODULES=["providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"]; public static function metadata(): array { return ['provider_id'=>self::PROVIDER_ID,'provider_name'=>self::PROVIDER_NAME,'layer'=>'API','status'=>'NOT_CONFIGURED','live_connection_verified'=>false,'modules'=>self::MODULES]; } }
