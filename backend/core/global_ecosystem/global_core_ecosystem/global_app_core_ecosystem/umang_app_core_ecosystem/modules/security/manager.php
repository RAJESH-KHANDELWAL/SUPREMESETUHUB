<?php
/** security metadata manager for UMANG APP CORE. */
final class UmangSecurityCoreModule { public const PROVIDER_ID='umang'; public const MODULE_ID='security'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
