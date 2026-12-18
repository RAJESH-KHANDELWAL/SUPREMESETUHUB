<?php
/** capabilities metadata manager for Truecaller APP CORE. */
final class TruecallerCapabilitiesCoreModule { public const PROVIDER_ID='truecaller'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
