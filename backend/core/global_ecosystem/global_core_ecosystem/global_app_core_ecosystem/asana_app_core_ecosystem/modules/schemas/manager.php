<?php
/** schemas metadata manager for Asana APP CORE. */
final class AsanaSchemasCoreModule { public const PROVIDER_ID='asana'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
