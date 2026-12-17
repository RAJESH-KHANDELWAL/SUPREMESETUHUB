<?php
/** capabilities metadata manager for BharatGPT APP CORE. */
final class BharatgptCapabilitiesCoreModule { public const PROVIDER_ID='bharatgpt'; public const MODULE_ID='capabilities'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
