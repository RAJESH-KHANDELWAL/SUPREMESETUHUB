<?php
/** capabilities metadata manager for Squarespace APP CORE. */
final class SquarespaceCapabilitiesCoreModule { public const PROVIDER_ID='squarespace'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
