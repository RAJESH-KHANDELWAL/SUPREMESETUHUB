<?php
/** security metadata manager for F-Droid APP CORE. */
final class FDroidSecurityCoreModule { public const PROVIDER_ID='f_droid'; public const MODULE_ID='security'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
