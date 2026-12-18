<?php
/** authentication metadata manager for F-Droid APP CORE. */
final class FDroidAuthenticationCoreModule { public const PROVIDER_ID='f_droid'; public const MODULE_ID='authentication'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
