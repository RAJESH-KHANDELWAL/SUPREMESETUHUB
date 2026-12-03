<?php
/** schemas metadata manager for BHIM APP CORE. */
final class BhimSchemasCoreModule { public const PROVIDER_ID='bhim'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
