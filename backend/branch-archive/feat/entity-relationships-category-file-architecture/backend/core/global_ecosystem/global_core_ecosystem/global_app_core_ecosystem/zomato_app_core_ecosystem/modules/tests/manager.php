<?php
/** tests metadata manager for Zomato APP CORE. */
final class ZomatoTestsCoreModule { public const PROVIDER_ID='zomato'; public const MODULE_ID='tests'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
