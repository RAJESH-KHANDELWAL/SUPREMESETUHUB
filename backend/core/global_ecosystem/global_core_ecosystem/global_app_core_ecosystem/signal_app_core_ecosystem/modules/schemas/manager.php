<?php
/** schemas metadata manager for Signal APP CORE. */
final class SignalSchemasCoreModule { public const PROVIDER_ID='signal'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
