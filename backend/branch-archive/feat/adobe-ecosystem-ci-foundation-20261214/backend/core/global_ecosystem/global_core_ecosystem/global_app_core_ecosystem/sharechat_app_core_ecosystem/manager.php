<?php
/** Read-only ShareChat APP CORE package manager. */
final class SharechatAppCoreManager { public const PROVIDER_ID='sharechat'; public const PROVIDER_NAME='ShareChat'; public const MODULES=["authentication","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]; public static function metadata(): array { return ['provider_id'=>self::PROVIDER_ID,'provider_name'=>self::PROVIDER_NAME,'layer'=>'CORE','status'=>'CATALOG_ONLY','live_connection_verified'=>false,'modules'=>self::MODULES]; } }
