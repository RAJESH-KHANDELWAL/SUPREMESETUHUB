<?php
/** capabilities metadata manager for Zomato APP CORE. */
final class ZomatoCapabilitiesCoreModule { public const PROVIDER_ID='zomato'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
