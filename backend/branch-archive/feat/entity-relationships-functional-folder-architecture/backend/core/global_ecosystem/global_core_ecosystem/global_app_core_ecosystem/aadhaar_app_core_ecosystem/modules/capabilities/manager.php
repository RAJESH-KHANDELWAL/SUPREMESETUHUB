<?php
/** capabilities metadata manager for Aadhaar APP CORE. */
final class AadhaarCapabilitiesCoreModule { public const PROVIDER_ID='aadhaar'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
