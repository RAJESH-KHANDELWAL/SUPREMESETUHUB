<?php
/** schemas metadata manager for Tencent APP CORE. */
final class TencentSchemasCoreModule { public const PROVIDER_ID='tencent'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
