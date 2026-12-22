<?php
/** adapters metadata manager for Zomato APP API. */
final class ZomatoAdaptersApiModule { public const PROVIDER_ID='zomato'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
