<?php
/** capabilities metadata manager for Meesho APP CORE. */
final class MeeshoCapabilitiesCoreModule { public const PROVIDER_ID='meesho'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
