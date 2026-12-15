<?php
/** adapters metadata manager for F-Droid APP API. */
final class FDroidAdaptersApiModule { public const PROVIDER_ID='f_droid'; public const MODULE_ID='adapters'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
