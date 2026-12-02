<?php
/** models metadata manager for Zomato APP CORE. */
final class ZomatoModelsCoreModule { public const PROVIDER_ID='zomato'; public const MODULE_ID='models'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
