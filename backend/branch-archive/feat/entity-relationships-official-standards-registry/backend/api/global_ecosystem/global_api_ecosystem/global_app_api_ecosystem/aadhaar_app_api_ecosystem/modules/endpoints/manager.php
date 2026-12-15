<?php
/** endpoints metadata manager for Aadhaar APP API. */
final class AadhaarEndpointsApiModule { public const PROVIDER_ID='aadhaar'; public const MODULE_ID='endpoints'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
