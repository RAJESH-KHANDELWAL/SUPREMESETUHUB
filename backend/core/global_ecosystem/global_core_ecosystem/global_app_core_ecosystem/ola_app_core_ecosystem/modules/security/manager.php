<?php
/** security metadata manager for Ola APP CORE. */
final class OlaSecurityCoreModule { public const PROVIDER_ID='ola'; public const MODULE_ID='security'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
