<?php
/** capabilities metadata manager for Inshorts APP CORE. */
final class InshortsCapabilitiesCoreModule { public const PROVIDER_ID='inshorts'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
