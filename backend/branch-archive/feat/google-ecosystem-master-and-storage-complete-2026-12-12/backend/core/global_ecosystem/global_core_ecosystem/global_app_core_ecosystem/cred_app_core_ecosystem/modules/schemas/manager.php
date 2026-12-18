<?php
/** schemas metadata manager for CRED APP CORE. */
final class CredSchemasCoreModule { public const PROVIDER_ID='cred'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
