<?php
/** Read-only F-Droid APP CORE package manager. */
final class FDroidAppCoreManager { public const PROVIDER_ID='f_droid'; public const PROVIDER_NAME='F-Droid'; public const MODULES=["authentication","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]; public static function metadata(): array { return ['provider_id'=>self::PROVIDER_ID,'provider_name'=>self::PROVIDER_NAME,'layer'=>'CORE','status'=>'CATALOG_ONLY','live_connection_verified'=>false,'modules'=>self::MODULES]; } }
