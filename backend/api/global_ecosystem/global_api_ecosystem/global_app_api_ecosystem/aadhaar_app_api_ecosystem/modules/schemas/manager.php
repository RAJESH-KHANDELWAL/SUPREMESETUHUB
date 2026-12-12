<?php
/** schemas metadata manager for Aadhaar APP API. */
final class AadhaarSchemasApiModule { public const PROVIDER_ID='aadhaar'; public const MODULE_ID='schemas'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
