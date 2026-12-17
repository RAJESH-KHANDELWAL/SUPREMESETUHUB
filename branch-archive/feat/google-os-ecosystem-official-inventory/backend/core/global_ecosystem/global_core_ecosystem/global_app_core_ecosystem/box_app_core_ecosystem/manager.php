<?php
/** Read-only Box APP CORE package manager. */
final class BoxAppCoreManager { public const PROVIDER_ID='box'; public const PROVIDER_NAME='Box'; public const MODULES=["authentication","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]; public static function metadata(): array { return ['provider_id'=>self::PROVIDER_ID,'provider_name'=>self::PROVIDER_NAME,'layer'=>'CORE','status'=>'CATALOG_ONLY','live_connection_verified'=>false,'modules'=>self::MODULES]; } }
