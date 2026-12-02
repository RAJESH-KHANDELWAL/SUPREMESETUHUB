<?php
/** capabilities metadata manager for Swiggy APP CORE. */
final class SwiggyCapabilitiesCoreModule { public const PROVIDER_ID='swiggy'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
