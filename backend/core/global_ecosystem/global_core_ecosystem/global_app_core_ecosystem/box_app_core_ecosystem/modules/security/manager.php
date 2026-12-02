<?php
/** security metadata manager for Box APP CORE. */
final class BoxSecurityCoreModule { public const PROVIDER_ID='box'; public const MODULE_ID='security'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
