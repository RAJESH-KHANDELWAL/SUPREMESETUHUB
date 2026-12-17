<?php
/** schemas metadata manager for UMANG APP CORE. */
final class UmangSchemasCoreModule { public const PROVIDER_ID='umang'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
