<?php
/** capabilities metadata manager for Google Play APP CORE. */
final class GooglePlayCapabilitiesCoreModule { public const PROVIDER_ID='google_play'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
