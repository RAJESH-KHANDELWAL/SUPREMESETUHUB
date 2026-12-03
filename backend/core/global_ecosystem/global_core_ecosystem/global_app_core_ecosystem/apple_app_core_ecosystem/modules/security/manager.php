<?php
/** security metadata manager for Apple APP CORE. */
final class AppleSecurityCoreModule { public const PROVIDER_ID='apple'; public const MODULE_ID='security'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
