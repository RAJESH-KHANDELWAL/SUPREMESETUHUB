<?php
/** authentication metadata manager for Zomato APP API. */
final class ZomatoAuthenticationApiModule { public const PROVIDER_ID='zomato'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
