<?php
/** capabilities metadata manager for Zoho APP CORE. */
final class ZohoCapabilitiesCoreModule { public const PROVIDER_ID='zoho'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
