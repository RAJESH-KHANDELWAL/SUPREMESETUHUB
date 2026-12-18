<?php
/** Read-only IRCTC APP CORE package manager. */
final class IrctcAppCoreManager { public const PROVIDER_ID='irctc'; public const PROVIDER_NAME='IRCTC'; public const MODULES=["authentication","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]; public static function metadata(): array { return ['provider_id'=>self::PROVIDER_ID,'provider_name'=>self::PROVIDER_NAME,'layer'=>'CORE','status'=>'CATALOG_ONLY','live_connection_verified'=>false,'modules'=>self::MODULES]; } }
