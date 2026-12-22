<?php
/** docs metadata manager for F-Droid APP CORE. */
final class FDroidDocsCoreModule { public const PROVIDER_ID='f_droid'; public const MODULE_ID='docs'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
