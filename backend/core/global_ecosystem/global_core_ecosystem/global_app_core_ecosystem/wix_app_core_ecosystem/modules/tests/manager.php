<?php
/** tests metadata manager for Wix APP CORE. */
final class WixTestsCoreModule { public const PROVIDER_ID='wix'; public const MODULE_ID='tests'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
