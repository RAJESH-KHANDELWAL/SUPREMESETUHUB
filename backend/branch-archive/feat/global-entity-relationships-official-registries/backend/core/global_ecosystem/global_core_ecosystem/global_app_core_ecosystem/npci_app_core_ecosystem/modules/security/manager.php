<?php
/** security metadata manager for NPCI APP CORE. */
final class NpciSecurityCoreModule { public const PROVIDER_ID='npci'; public const MODULE_ID='security'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
