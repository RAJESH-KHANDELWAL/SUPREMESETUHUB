<?php
/** lifecycle metadata manager for Aadhaar APP CORE. */
final class AadhaarLifecycleCoreModule { public const PROVIDER_ID='aadhaar'; public const MODULE_ID='lifecycle'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
