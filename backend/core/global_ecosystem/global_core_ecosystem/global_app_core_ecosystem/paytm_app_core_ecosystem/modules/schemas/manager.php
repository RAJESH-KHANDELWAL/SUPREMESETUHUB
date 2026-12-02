<?php
/** schemas metadata manager for Paytm APP CORE. */
final class PaytmSchemasCoreModule { public const PROVIDER_ID='paytm'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
