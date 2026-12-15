<?php
/** schemas metadata manager for IRCTC APP API. */
final class IrctcSchemasApiModule { public const PROVIDER_ID='irctc'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
