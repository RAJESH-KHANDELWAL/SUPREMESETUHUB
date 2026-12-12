<?php
/** docs metadata manager for Wix APP CORE. */
final class WixDocsCoreModule { public const PROVIDER_ID='wix'; public const MODULE_ID='docs'; public static function metadata(): array { $f=__DIR__.'/module.json'; return is_file($f)?(json_decode(file_get_contents($f),true)??[]):[]; } }
